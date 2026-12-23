#!/usr/bin/env python3
"""Brain Local Read-Only Memory MCP Server & CLI.

Zero-dependency (Python stdlib only) MCP server over stdio (JSON-RPC 2.0) and CLI
exposing OpenAgentOS's three-tier memory architecture:
  - semantic:   Brain/05_PERMANENT_NOTES, 17_DECISION_LOGS, 02_AREAS/knowledge-vault
  - episodic:   Brain/18_REFLECTIONS, System/09_RUNTIME
  - procedural: .agents/skills, .agents/workflows, System/02_SKILLS, 03_WORKFLOWS
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#[^\]|]+)?(?:\|[^\]]+)?\]\]")
TOKEN_RE = re.compile(r"[a-z0-9_]{2,}")

MEMORY_TIERS: dict[str, list[str]] = {
    "semantic": [
        "Brain/05_PERMANENT_NOTES",
        "Brain/17_DECISION_LOGS",
        "Brain/02_AREAS/knowledge-vault",
    ],
    "episodic": [
        "Brain/18_REFLECTIONS",
        "System/09_RUNTIME",
    ],
    "procedural": [
        ".agents/skills",
        ".agents/workflows",
        "System/02_SKILLS",
        "System/03_WORKFLOWS",
    ],
}


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def extract_wikilinks(text: str) -> list[str]:
    seen: set[str] = set()
    links: list[str] = []
    for match in WIKILINK_RE.findall(text):
        clean = match.strip()
        if clean and clean not in seen:
            seen.add(clean)
            links.append(clean)
    return links


def extract_title(path: Path, text: str) -> str:
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("# "):
            return stripped[2:].strip()
    return path.stem


def _cosine_sim(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na > 0 and nb > 0 else 0.0


class BrainIndex:
    """In-memory graph + lexical index over OpenAgentOS memory tiers."""

    def __init__(self, root: Path = REPO_ROOT) -> None:
        self.root = root.resolve()
        self.docs: dict[str, dict[str, Any]] = {}
        self.stem_to_paths: dict[str, list[str]] = defaultdict(list)
        self.backlinks: dict[str, set[str]] = defaultdict(set)
        self.df: Counter[str] = Counter()
        self._build()

    def _build(self) -> None:
        for tier, rel_dirs in MEMORY_TIERS.items():
            for rel_dir in rel_dirs:
                base = self.root / rel_dir
                if not base.exists():
                    continue
                for path in base.rglob("*.md"):
                    if path.name.lower() == "readme.md" and tier != "procedural":
                        continue
                    try:
                        text = path.read_text(encoding="utf-8", errors="ignore")
                    except OSError:
                        continue
                    rel_path = path.relative_to(self.root).as_posix()
                    tokens = tokenize(text)
                    tf = Counter(tokens)
                    for tok in tf:
                        self.df[tok] += 1
                    wikilinks = extract_wikilinks(text)
                    title = extract_title(path, text)
                    mtime = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
                    self.docs[rel_path] = {
                        "path": rel_path,
                        "stem": path.stem,
                        "title": title,
                        "tier": tier,
                        "tf": tf,
                        "length": max(len(tokens), 1),
                        "wikilinks": wikilinks,
                        "mtime": mtime,
                        "text": text,
                    }
                    self.stem_to_paths[path.stem.lower()].append(rel_path)

        # Resolve backlinks by note stem
        for rel_path, doc in self.docs.items():
            for target in doc["wikilinks"]:
                target_stem = Path(target).stem.lower()
                for target_path in self.stem_to_paths.get(target_stem, []):
                    if target_path != rel_path:
                        self.backlinks[target_path].add(rel_path)

    def query(self, query_text: str, memory_type: str = "all", top_k: int = 5, use_embeddings: bool = False) -> list[dict[str, Any]]:
        q_tokens = tokenize(query_text)
        if not q_tokens:
            return []

        q_vec = None
        if use_embeddings:
            try:
                import llm_client
                q_vec = llm_client.ollama_embed(query_text)
            except Exception:
                q_vec = None

        n_docs = max(len(self.docs), 1)
        results: list[tuple[float, dict[str, Any]]] = []

        for rel_path, doc in self.docs.items():
            if memory_type != "all" and doc["tier"] != memory_type:
                continue

            score = 0.0
            tf = doc["tf"]
            for tok in q_tokens:
                if tok in tf:
                    idf = math.log(1.0 + (n_docs - self.df[tok] + 0.5) / (self.df[tok] + 0.5))
                    tf_norm = (tf[tok] * 2.2) / (tf[tok] + 1.2 * (0.25 + 0.75 * (doc["length"] / 300.0)))
                    score += idf * tf_norm

            if score <= 0.0 and q_vec is None:
                continue

            if q_vec is not None:
                try:
                    import llm_client
                    doc_vec = llm_client.ollama_embed(f"{doc['title']}\n{doc['text'][:1500]}")
                    if doc_vec is not None:
                        sim = max(0.0, _cosine_sim(q_vec, doc_vec))
                        score += sim * 4.0
                except Exception:
                    pass

            if score <= 0.0:
                continue

            # Boost title/path matches and graph centrality
            title_lower = doc["title"].lower()
            path_lower = rel_path.lower()
            for tok in q_tokens:
                if tok in title_lower:
                    score *= 1.35
                elif tok in path_lower:
                    score *= 1.15

            in_deg = len(self.backlinks.get(rel_path, set()))
            if in_deg > 0:
                score *= 1.0 + min(0.25, 0.05 * in_deg)

            results.append((score, doc))

        results.sort(key=lambda item: item[0], reverse=True)
        out: list[dict[str, Any]] = []
        for score, doc in results[: max(1, min(top_k, 20))]:
            excerpt = self._best_excerpt(doc["text"], q_tokens)
            out.append(
                {
                    "path": doc["path"],
                    "title": doc["title"],
                    "memory_tier": doc["tier"],
                    "score": round(score, 4),
                    "backlink_count": len(self.backlinks.get(doc["path"], set())),
                    "wikilinks": doc["wikilinks"][:10],
                    "excerpt": excerpt,
                }
            )
        return out

    @staticmethod
    def _best_excerpt(text: str, q_tokens: list[str], max_chars: int = 320) -> str:
        lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("---")]
        for ln in lines:
            low = ln.lower()
            if any(tok in low for tok in q_tokens):
                return ln[:max_chars] + ("..." if len(ln) > max_chars else "")
        joined = " ".join(lines[:3])
        return joined[:max_chars] + ("..." if len(joined) > max_chars else "")

    def note_graph(self, note_name: str) -> dict[str, Any]:
        stem = Path(note_name).stem.lower()
        matches = self.stem_to_paths.get(stem, [])
        if not matches:
            # Fallback substring search on path
            matches = [p for p in self.docs if stem in p.lower()][:5]
        if not matches:
            return {"found": False, "note_name": note_name, "error": "Note not found in indexed memory tiers."}

        target_path = matches[0]
        doc = self.docs[target_path]
        return {
            "found": True,
            "path": target_path,
            "title": doc["title"],
            "memory_tier": doc["tier"],
            "outgoing_wikilinks": doc["wikilinks"],
            "incoming_backlinks": sorted(self.backlinks.get(target_path, set())),
            "other_matches": matches[1:],
        }

    def vault_health(self, stale_days: int = 90) -> dict[str, Any]:
        inbox_dir = self.root / "Brain" / "01_INBOX"
        inbox_items = []
        if inbox_dir.exists():
            inbox_items = [
                p.relative_to(self.root).as_posix()
                for p in sorted(inbox_dir.rglob("*.md"))
                if p.name.lower() != "readme.md"
            ]

        now = datetime.now(tz=timezone.utc)
        orphan_permanent: list[str] = []
        stale_notes: list[dict[str, Any]] = []
        tier_counts: Counter[str] = Counter()

        for rel_path, doc in self.docs.items():
            tier_counts[doc["tier"]] += 1
            if rel_path.startswith("Brain/05_PERMANENT_NOTES/"):
                if len(self.backlinks.get(rel_path, set())) == 0:
                    orphan_permanent.append(rel_path)
            age_days = (now - doc["mtime"]).days
            if age_days >= stale_days and doc["tier"] in ("semantic", "episodic"):
                stale_notes.append({"path": rel_path, "days_since_modified": age_days})

        stale_notes.sort(key=lambda x: x["days_since_modified"], reverse=True)
        return {
            "indexed_notes": dict(tier_counts),
            "inbox_pending_count": len(inbox_items),
            "inbox_pending": inbox_items[:25],
            "orphan_permanent_notes_count": len(orphan_permanent),
            "orphan_permanent_notes": sorted(orphan_permanent)[:25],
            "stale_notes_count": len(stale_notes),
            "stale_notes_top": stale_notes[:15],
        }

    def read_note(self, relative_path: str, max_chars: int = 4000) -> dict[str, Any]:
        clean_rel = relative_path.replace("\\", "/").lstrip("/")
        target = (self.root / clean_rel).resolve()
        try:
            target.relative_to(self.root)
        except ValueError:
            return {"error": "Access denied: path escapes OpenAgentOS root."}
        if not target.exists() or not target.is_file():
            return {"error": f"File not found: {clean_rel}"}
        text = target.read_text(encoding="utf-8", errors="ignore")
        truncated = len(text) > max_chars
        return {
            "path": target.relative_to(self.root).as_posix(),
            "truncated": truncated,
            "content": text[:max_chars],
        }


MCP_TOOLS = [
    {
        "name": "query_memory",
        "description": "Search OpenAgentOS memory across semantic (permanent notes, ADRs, vault), episodic (reflections, runtime), and procedural (skills, workflows) tiers.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search query keywords or concepts."},
                "memory_type": {
                    "type": "string",
                    "enum": ["all", "semantic", "episodic", "procedural"],
                    "default": "all",
                },
                "top_k": {"type": "integer", "default": 5, "minimum": 1, "maximum": 20},
            },
            "required": ["query"],
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "get_note_graph",
        "description": "Return outgoing [[WikiLinks]] and incoming backlinks for a note in OpenAgentOS.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "note_name": {"type": "string", "description": "Note filename, stem, or relative path."},
            },
            "required": ["note_name"],
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "list_vault_health",
        "description": "Report 01_INBOX pending captures, orphan permanent notes, and stale notes.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "stale_days": {"type": "integer", "default": 90, "minimum": 1},
            },
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
    {
        "name": "read_memory_note",
        "description": "Read a markdown note safely within the OpenAgentOS repository.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "relative_path": {"type": "string", "description": "Path relative to OpenAgentOS root."},
                "max_chars": {"type": "integer", "default": 4000, "minimum": 200, "maximum": 20000},
            },
            "required": ["relative_path"],
        },
        "annotations": {
            "readOnlyHint": True,
            "destructiveHint": False,
            "idempotentHint": True,
            "openWorldHint": False,
        },
    },
]


def handle_tool_call(index: BrainIndex, name: str, arguments: dict[str, Any]) -> dict[str, Any]:
    if name == "query_memory":
        data = index.query(
            query_text=str(arguments.get("query", "")),
            memory_type=str(arguments.get("memory_type", "all")),
            top_k=int(arguments.get("top_k", 5)),
        )
    elif name == "get_note_graph":
        data = index.note_graph(str(arguments.get("note_name", "")))
    elif name == "list_vault_health":
        data = index.vault_health(stale_days=int(arguments.get("stale_days", 90)))
    elif name == "read_memory_note":
        data = index.read_note(
            relative_path=str(arguments.get("relative_path", "")),
            max_chars=int(arguments.get("max_chars", 4000)),
        )
    else:
        return {"isError": True, "content": [{"type": "text", "text": f"Unknown tool: {name}"}]}

    return {"content": [{"type": "text", "text": json.dumps(data, indent=2)}]}


def run_mcp_stdio() -> None:
    index = BrainIndex()
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue

        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}

        if method == "notifications/initialized":
            continue
        if method == "initialize":
            result: Any = {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "Brain-memory", "version": "1.0.0"},
            }
        elif method == "tools/list":
            result = {"tools": MCP_TOOLS}
        elif method == "tools/call":
            result = handle_tool_call(index, params.get("name", ""), params.get("arguments") or {})
        else:
            if req_id is not None:
                sys.stdout.write(
                    json.dumps({"jsonrpc": "2.0", "id": req_id, "error": {"code": -32601, "message": f"Method not found: {method}"}}) + "\n"
                )
                sys.stdout.flush()
            continue

        if req_id is not None:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": req_id, "result": result}) + "\n")
            sys.stdout.flush()


def main() -> None:
    parser = argparse.ArgumentParser(description="Brain Read-Only Memory MCP Server & CLI")
    parser.add_argument("--cli", choices=["query", "graph", "health", "read"], help="Run a one-shot CLI query instead of MCP stdio.")
    parser.add_argument("--q", default="", help="Search query for --cli query")
    parser.add_argument("--tier", default="all", choices=["all", "semantic", "episodic", "procedural"])
    parser.add_argument("--top-k", type=int, default=5)
    parser.add_argument("--note", default="", help="Note name/path for --cli graph or read")
    parser.add_argument("--stale-days", type=int, default=90)
    parser.add_argument("--embeddings", action="store_true", help="Blend local Ollama embeddings with BM25.")
    args = parser.parse_args()

    if not args.cli:
        run_mcp_stdio()
        return

    index = BrainIndex()
    if args.cli == "query":
        out = index.query(args.q, memory_type=args.tier, top_k=args.top_k, use_embeddings=args.embeddings)
    elif args.cli == "graph":
        out = index.note_graph(args.note)
    elif args.cli == "health":
        out = index.vault_health(stale_days=args.stale_days)
    else:
        out = index.read_note(args.note)
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
