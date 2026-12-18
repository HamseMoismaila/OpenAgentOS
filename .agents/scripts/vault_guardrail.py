#!/usr/bin/env python3
"""OpenAgentOS PreToolUse Vault Guardrail Hook for Antigravity.

Enforces OpenAgentOS Operating Rules on writes/edits targeting `Brain/`:
1. OneDrive-safe file paths (no illegal characters, trailing dots/spaces, reserved names, or >255 char paths).
2. Obsidian `[[WikiLinks]]` instead of relative Markdown `.md` file links inside vault prose.
3. Prompts for confirmation (`ask`) if a note looks like a live Kanban/sprint task board.
"""

import json
import os
import re
import sys

ILLEGAL_CHARS_RE = re.compile(r'[*?"<>|:]')
RESERVED_NAMES = {
    "CON", "PRN", "AUX", "NUL",
    *(f"COM{i}" for i in range(1, 10)),
    *(f"LPT{i}" for i in range(1, 10)),
}
FENCED_CODE_RE = re.compile(r"```[\s\S]*?```|`[^`\n]+`")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\s]+)\)")
EXTERNAL_SCHEMES = ("http://", "https://", "file://", "conversation://", "mailto:", "#")
LIVE_TRACKER_NAME_RE = re.compile(
    r"(kanban|sprint[_-]?board|daily[_-]?checklist|todo[_-]?list)",
    re.IGNORECASE,
)


def strip_code_blocks(markdown_text: str) -> str:
    return FENCED_CODE_RE.sub("", markdown_text)


def check_onedrive_path(raw_path: str) -> str | None:
    if len(raw_path) > 255:
        return f"Path length ({len(raw_path)}) exceeds safe OneDrive/Windows limit (255 chars)."

    norm = raw_path.replace("\\", "/")
    idx = norm.lower().find("brain/")
    rel_part = norm[idx:] if idx != -1 else norm

    for segment in rel_part.split("/"):
        if not segment:
            continue
        if ILLEGAL_CHARS_RE.search(segment):
            return f"Path segment '{segment}' contains characters unsafe for OneDrive/Windows (* ? \" < > | :)."
        if segment != segment.strip() or segment.endswith("."):
            return f"Path segment '{segment}' has leading/trailing spaces or a trailing period (unsafe on OneDrive)."
        stem = segment.split(".")[0].upper()
        if stem in RESERVED_NAMES:
            return f"Path segment '{segment}' uses a reserved Windows device name."
    return None


def find_relative_md_links(prose: str) -> list[str]:
    offenders = []
    for label, target in MD_LINK_RE.findall(prose):
        lower_target = target.lower()
        if lower_target.startswith(EXTERNAL_SCHEMES):
            continue
        base_target = lower_target.split("#", 1)[0]
        if base_target.endswith(".md"):
            offenders.append(f"[{label}]({target})")
    return offenders


def looks_like_live_tracker(raw_path: str, prose: str) -> bool:
    basename = os.path.basename(raw_path.replace("\\", "/"))
    if LIVE_TRACKER_NAME_RE.search(basename):
        return True
    lower_prose = prose.lower()
    if "## backlog" in lower_prose and "## in progress" in lower_prose:
        return True
    return False


def evaluate(payload: dict) -> dict:
    tool_call = payload.get("toolCall") or {}
    tool_name = tool_call.get("name", "")
    if tool_name not in ("write_file", "edit_file"):
        return {"decision": "allow"}

    args = tool_call.get("args") or {}
    target_path = args.get("Path") or args.get("TargetFile") or ""
    if not target_path or "brain/" not in target_path.replace("\\", "/").lower():
        return {"decision": "allow"}

    # 1. OneDrive-safe path enforcement
    path_error = check_onedrive_path(target_path)
    if path_error:
        return {
            "decision": "deny",
            "reason": f"OpenAgentOS Vault Guardrail (OneDrive Path Safety): {path_error}",
        }

    # Combine written or edited text and ignore fenced/inline code spans
    raw_text = "\n".join(
        filter(None, [args.get("Content", ""), args.get("Replacement", "")])
    )
    prose = strip_code_blocks(raw_text)

    # 2. Obsidian [[WikiLinks]] enforcement inside Brain
    bad_links = find_relative_md_links(prose)
    if bad_links:
        sample = ", ".join(bad_links[:3])
        return {
            "decision": "deny",
            "reason": (
                "OpenAgentOS Vault Guardrail (Obsidian Conventions): Inside `Brain/`, "
                f"use `[[WikiLinks]]` instead of relative Markdown `.md` links (found: {sample})."
            ),
        }

    # 3. Durable knowledge boundary check (warn/ask on kanbans or live sprint boards)
    if looks_like_live_tracker(target_path, prose):
        return {
            "decision": "ask",
            "reason": (
                "OpenAgentOS Operating Rule 1: `Brain/` is for durable knowledge only; "
                "live sprint tasks, kanbans, and daily checklists belong in external tools (Notion/GitHub). "
                "Allow writing this file anyway?"
            ),
        }

    return {"decision": "allow"}


def main() -> None:
    try:
        raw_input = sys.stdin.buffer.read().decode("utf-8", errors="replace").strip()
        payload = json.loads(raw_input) if raw_input else {}
        result = evaluate(payload)
    except Exception:
        # Fail open so an unexpected payload format never blocks your workflow
        result = {"decision": "allow"}

    sys.stdout.write(json.dumps(result) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
