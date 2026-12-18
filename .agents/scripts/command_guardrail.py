#!/usr/bin/env python3
"""OpenAgentOS PreToolUse Command Guardrail Hook for Antigravity.

Enforces tool-boundary safety on `run_command`:
1. Denies destructive git/filesystem commands (force-push, hard reset, recursive delete on Brain/root).
2. Prompts (`ask`) on unpinned MCP/package installs or commands inspecting secret/credential files.
"""

from __future__ import annotations

import json
import re
import sys

DESTRUCTIVE_PATTERNS = [
    (re.compile(r"\bgit\s+push\b.*(\s--force\b|\s-f\b)", re.IGNORECASE), "Force-push (`git push --force` / `-f`) is blocked."),
    (re.compile(r"\bgit\s+reset\s+--hard\b", re.IGNORECASE), "Hard reset (`git reset --hard`) is blocked to protect uncommitted work."),
    (re.compile(r"\brm\s+-rf\s+(/|~|\*|\.\.)\b", re.IGNORECASE), "Destructive recursive delete (`rm -rf`) is blocked."),
    (
        re.compile(r"\b(Remove-Item|ri|del|rd)\b.*Brain.*(-Recurse|-Force|/s)", re.IGNORECASE),
        "Recursive deletion targeting `Brain/` is blocked.",
    ),
]

SUPPLY_CHAIN_OR_SECRET_PATTERNS = [
    (
        re.compile(r"\b(irm|Invoke-RestMethod|curl|wget)\b.*\|\s*(iex|Invoke-Expression|bash|sh)\b", re.IGNORECASE),
        "Piping remote scripts directly into a shell (`curl|sh` or `irm|iex`) carries supply-chain risk.",
    ),
    (
        re.compile(r"\b(npx\s+-y\s+[^\s@]+|pip\s+install\s+[^\s=<>~]*mcp[^\s=<>~]*)\b", re.IGNORECASE),
        "Unpinned MCP/tool execution or install detected (pin an explicit version for supply-chain safety).",
    ),
    (
        re.compile(r"\b(Get-Content|cat|type|echo)\b.*(\.env\b|FIREBASE_TOKEN|GOOGLE_APPLICATION_CREDENTIALS)", re.IGNORECASE),
        "Command appears to read or print environment secrets/credentials.",
    ),
]


def evaluate(payload: dict) -> dict:
    tool_call = payload.get("toolCall") or {}
    if tool_call.get("name", "") != "run_command":
        return {"decision": "allow"}

    args = tool_call.get("args") or {}
    cmd = str(args.get("CommandLine") or args.get("command") or "").strip()
    if not cmd:
        return {"decision": "allow"}

    for pattern, reason in DESTRUCTIVE_PATTERNS:
        if pattern.search(cmd):
            return {
                "decision": "deny",
                "reason": f"OpenAgentOS Command Guardrail (Tool Boundary): {reason}",
            }

    for pattern, reason in SUPPLY_CHAIN_OR_SECRET_PATTERNS:
        if pattern.search(cmd):
            return {
                "decision": "ask",
                "reason": f"OpenAgentOS Command Guardrail (Supply-Chain / Secret Check): {reason} Proceed anyway?",
            }

    return {"decision": "allow"}


def main() -> None:
    try:
        raw_input = sys.stdin.buffer.read().decode("utf-8", errors="replace").strip()
        payload = json.loads(raw_input) if raw_input else {}
        result = evaluate(payload)
    except Exception:
        result = {"decision": "allow"}

    sys.stdout.write(json.dumps(result) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
