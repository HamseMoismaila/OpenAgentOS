#!/usr/bin/env python3
"""Distill System/09_RUNTIME/agent_reflections.md into actionable ADR & Skill candidates."""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
REFLECTIONS_PATH = REPO_ROOT / "System" / "09_RUNTIME" / "agent_reflections.md"

FIELD_RE = re.compile(r"^\*\*(Date|Agent Role|Task|What Worked|What Failed/Was Hard|Future Advice):\*\*\s*(.+)$")

THEME_KEYWORDS: dict[str, tuple[str, ...]] = {
    "Vault & Guardrails": ("vault", "inbox", "wikilink", "artifactmetadata", "validate_vault", "grep", "obsidian"),
    "Frontend & UI": ("svg", "react", "typescript", "vite", "framer", "tailwind", "tsc", "navbar", "theme"),
    "Git & CLI Automation": ("git", "gh", "cli", "script", "cleanup", "powershell", "remove-item"),
    "Architecture & Diagrams": ("mermaid", "diagram", "architecture", "sequence", "layer"),
    "Research & Strategy": ("resume", "cv", "financial", "savings", "budget", "literature", "research"),
}


def parse_reflections(text: str) -> list[dict[str, str]]:
    entries: list[dict[str, str]] = []
    current: dict[str, str] = {}
    in_log = False

    for line in text.splitlines():
        stripped = line.strip()
        if stripped == "## The Log":
            in_log = True
            continue
        if not in_log:
            continue

        match = FIELD_RE.match(stripped)
        if match:
            key, val = match.group(1), match.group(2).strip()
            if key == "Date" and current:
                entries.append(current)
                current = {}
            current[key] = val

    if current:
        entries.append(current)
    return entries


def classify_theme(entry: dict[str, str]) -> str:
    blob = " ".join(entry.values()).lower()
    for theme, keywords in THEME_KEYWORDS.items():
        if any(kw in blob for kw in keywords):
            return theme
    return "General Operations"


def distill(entries: list[dict[str, str]]) -> dict[str, Any]:
    by_theme: dict[str, list[dict[str, str]]] = defaultdict(list)
    by_role: dict[str, int] = defaultdict(int)

    for entry in entries:
        theme = classify_theme(entry)
        by_theme[theme].append(entry)
        by_role[entry.get("Agent Role", "Unknown")] += 1

    skill_candidates: list[dict[str, str]] = []
    adr_candidates: list[dict[str, str]] = []

    for theme, items in sorted(by_theme.items()):
        advices = [it["Future Advice"] for it in items if "Future Advice" in it]
        if theme in ("Vault & Guardrails", "Architecture & Diagrams", "Git & CLI Automation") and advices:
            skill_candidates.append(
                {
                    "theme": theme,
                    "count": str(len(items)),
                    "latest_advice": advices[-1],
                    "target_skill": ".agents/skills/vault-manager/SKILL.md"
                    if "Vault" in theme
                    else ".agents/skills/builder-projects/SKILL.md",
                }
            )
        if len(items) >= 2 and advices:
            adr_candidates.append(
                {
                    "theme": theme,
                    "occurrences": str(len(items)),
                    "recommended_adr_dir": "Brain/17_DECISION_LOGS/",
                    "summary": advices[-1],
                }
            )

    return {
        "total_reflections": len(entries),
        "roles_count": dict(sorted(by_role.items(), key=lambda x: x[1], reverse=True)),
        "themes": {theme: len(items) for theme, items in sorted(by_theme.items())},
        "skill_update_candidates": skill_candidates,
        "adr_promotion_candidates": adr_candidates,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Distill OpenAgentOS agent_reflections.md into Skill & ADR candidates.")
    parser.add_argument("--json", action="store_true", help="Print JSON output instead of Markdown summary.")
    args = parser.parse_args()

    if not REFLECTIONS_PATH.exists():
        print(f"Error: {REFLECTIONS_PATH} not found.")
        return 1

    entries = parse_reflections(REFLECTIONS_PATH.read_text(encoding="utf-8", errors="ignore"))
    report = distill(entries)

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    print("=" * 60)
    print("         OpenAgentOS AGENT REFLECTIONS DISTILLATION")
    print("=" * 60)
    print(f"Total Reflections Parsed: {report['total_reflections']}")
    print("\nThemes:")
    for theme, count in report["themes"].items():
        print(f"  - {theme:<26}: {count}")

    print("\nSkill Update Candidates:")
    for item in report["skill_update_candidates"]:
        print(f"  - [{item['theme']}] -> {item['target_skill']}")
        print(f"    Latest advice: {item['latest_advice']}")

    print("\nADR Promotion Candidates (Brain/17_DECISION_LOGS/):")
    for item in report["adr_promotion_candidates"]:
        print(f"  - [{item['theme']}] ({item['occurrences']} entries): {item['summary']}")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
