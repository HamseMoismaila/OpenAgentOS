#!/usr/bin/env python3
"""OpenAgentOS Unified CLI (Fabric-style Unix-pipeable patterns + Memory + Evals)."""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATTERNS_DIR = ROOT / "patterns"
SCRIPTS_DIR = ROOT / "System" / "scripts"
EVALS_SCRIPT = ROOT / "Eval-Harness" / "evaluation" / "run_evals.py"
BENCH_SCRIPT = ROOT / "Eval-Harness" / "evaluation" / "run_llm_benchmark.py"

if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import llm_client  # noqa: E402


def list_patterns() -> list[str]:
    if not PATTERNS_DIR.exists():
        return []
    return sorted(
        p.name for p in PATTERNS_DIR.iterdir()
        if p.is_dir() and (p / "system.md").is_file()
    )


def compose_pattern(pattern_name: str, stdin_text: str) -> str:
    pattern_file = PATTERNS_DIR / pattern_name / "system.md"
    if not pattern_file.is_file():
        available = ", ".join(list_patterns()) or "none"
        raise SystemExit(f"Pattern '{pattern_name}' not found. Available: {available}")
    system_prompt = pattern_file.read_text(encoding="utf-8").rstrip()
    user_input = stdin_text.strip()
    if user_input:
        return f"{system_prompt}\n\n{user_input}\n"
    return f"{system_prompt}\n"


def save_to_inbox(pattern_name: str, output_text: str) -> Path:
    inbox_dir = ROOT / "Brain" / "01_INBOX"
    inbox_dir.mkdir(parents=True, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
    safe_pat = re.sub(r"[^a-zA-Z0-9_-]", "_", pattern_name)
    out_path = inbox_dir / f"{ts}_{safe_pat}.md"
    out_path.write_text(output_text + "\n", encoding="utf-8")
    return out_path


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="openagentos",
        description="OpenAgentOS CLI: compose/run Fabric-style patterns, query Brain memory, and run evals.",
    )
    parser.add_argument("-p", "--pattern", help="Compose a pattern from patterns/<name>/system.md with stdin.")
    parser.add_argument("--run", action="store_true", help="Execute the composed pattern against an LLM provider.")
    parser.add_argument("--provider", choices=["ollama", "gemini", "openai", "anthropic"], help="LLM provider for --run.")
    parser.add_argument("--model", help="Model name override for --run.")
    parser.add_argument("--save", action="store_true", help="Save --run output into Brain/01_INBOX/.")
    parser.add_argument("-l", "--list-patterns", action="store_true", help="List available patterns.")
    parser.add_argument("-q", "--query", help="Query Brain memory (semantic, episodic, procedural).")
    parser.add_argument("--tier", default="all", choices=["all", "semantic", "episodic", "procedural"])
    parser.add_argument("--embeddings", action="store_true", help="Blend local Ollama embeddings with BM25 in --query.")
    parser.add_argument("--health", action="store_true", help="Check Brain vault inbox, orphan, and stale notes.")
    parser.add_argument("--eval", action="store_true", help="Run Eval-Harness trajectory & guardrail evals.")
    parser.add_argument("--benchmark", action="store_true", help="Run Eval-Harness counterfactual LLM benchmark.")
    parser.add_argument("--dry-run", action="store_true", help="Run --benchmark without live LLM calls.")
    parser.add_argument("--distill", action="store_true", help="Distill agent_reflections.md into Skill & ADR candidates.")
    args = parser.parse_args()

    if args.list_patterns:
        for name in list_patterns():
            print(name)
        return 0

    if args.pattern:
        stdin_text = "" if sys.stdin.isatty() else sys.stdin.read()
        composed = compose_pattern(args.pattern, stdin_text)
        if not args.run:
            print(composed, end="")
            return 0
        try:
            response = llm_client.generate_text(composed, provider=args.provider, model=args.model)
        except RuntimeError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 1
        print(response)
        if args.save:
            saved = save_to_inbox(args.pattern, response)
            print(f"\n[Saved to {saved.relative_to(ROOT).as_posix()}]", file=sys.stderr)
        return 0

    if args.query:
        cmd = [sys.executable, str(SCRIPTS_DIR / "brain_memory_mcp.py"), "--cli", "query", "--q", args.query, "--tier", args.tier]
        if args.embeddings:
            cmd.append("--embeddings")
        return subprocess.call(cmd)

    if args.health:
        return subprocess.call([sys.executable, str(SCRIPTS_DIR / "brain_memory_mcp.py"), "--cli", "health"])

    if args.eval:
        return subprocess.call([sys.executable, str(EVALS_SCRIPT)])

    if args.benchmark:
        cmd = [sys.executable, str(BENCH_SCRIPT)]
        if args.provider:
            cmd.extend(["--provider", args.provider])
        if args.model:
            cmd.extend(["--model", args.model])
        if args.dry_run:
            cmd.append("--dry-run")
        return subprocess.call(cmd)

    if args.distill:
        return subprocess.call([sys.executable, str(SCRIPTS_DIR / "distill_reflections.py")])

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
