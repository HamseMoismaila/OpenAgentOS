#!/usr/bin/env python3
"""OpenAgentOS Unified CLI (Fabric-style Unix-pipeable patterns + Memory + Evals)."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PATTERNS_DIR = ROOT / "patterns"
SCRIPTS_DIR = ROOT / "System" / "scripts"
EVALS_SCRIPT = ROOT / "Eval-Harness" / "evaluation" / "run_evals.py"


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


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="openagentos",
        description="OpenAgentOS CLI: compose Fabric-style patterns, query Brain memory, and run evals.",
    )
    parser.add_argument("-p", "--pattern", help="Compose a pattern from patterns/<name>/system.md with stdin.")
    parser.add_argument("-l", "--list-patterns", action="store_true", help="List available patterns.")
    parser.add_argument("-q", "--query", help="Query Brain memory (semantic, episodic, procedural).")
    parser.add_argument("--tier", default="all", choices=["all", "semantic", "episodic", "procedural"])
    parser.add_argument("--health", action="store_true", help="Check Brain vault inbox, orphan, and stale notes.")
    parser.add_argument("--eval", action="store_true", help="Run Eval-Harness trajectory & guardrail evals.")
    parser.add_argument("--distill", action="store_true", help="Distill agent_reflections.md into Skill & ADR candidates.")
    args = parser.parse_args()

    if args.list_patterns:
        for name in list_patterns():
            print(name)
        return 0

    if args.pattern:
        stdin_text = "" if sys.stdin.isatty() else sys.stdin.read()
        print(compose_pattern(args.pattern, stdin_text), end="")
        return 0

    if args.query:
        return subprocess.call(
            [sys.executable, str(SCRIPTS_DIR / "brain_memory_mcp.py"), "--cli", "query", "--q", args.query, "--tier", args.tier]
        )

    if args.health:
        return subprocess.call([sys.executable, str(SCRIPTS_DIR / "brain_memory_mcp.py"), "--cli", "health"])

    if args.eval:
        return subprocess.call([sys.executable, str(EVALS_SCRIPT)])

    if args.distill:
        return subprocess.call([sys.executable, str(SCRIPTS_DIR / "distill_reflections.py")])

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
