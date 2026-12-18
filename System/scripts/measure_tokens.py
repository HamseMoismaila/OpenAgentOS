"""OpenAgentOS Token Usage & Budget Audit."""

from __future__ import annotations

import os
import sys

BUDGETS = {
    "skill_file_ceiling": 2500,
    "agent_file_ceiling": 1000,
    "system_prompt_ceiling": 1000,
}


def estimate_tokens(text: str) -> int:
    return len(text) // 4


def analyze_system_tokens(base_path: str) -> list[str]:
    print("=" * 60)
    print("         OPENAGENTOS TOKEN USAGE & BUDGET AUDIT")
    print("=" * 60)

    warnings: list[str] = []
    system_total = 0

    print("\n[1] CORE PROMPTS & CONFIGS:")
    for file in ("AGENTS.md", "README.md"):
        path = os.path.join(base_path, file)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8", errors="ignore") as f:
                tokens = estimate_tokens(f.read())
            system_total += tokens
            status = "OK"
            if file == "AGENTS.md" and tokens > BUDGETS["system_prompt_ceiling"]:
                status = f"WARNING (Ceiling: {BUDGETS['system_prompt_ceiling']})"
                warnings.append(f"{file} ({tokens} tokens) exceeds target ceiling.")
            print(f"  - {file:<28}: {tokens:>6} tokens  [{status}]")

    print("\n[2] NATIVE SKILLS (.agents/skills):")
    skills_root = os.path.join(base_path, ".agents", "skills")
    if os.path.exists(skills_root):
        for skill_dir in sorted(os.listdir(skills_root)):
            skill_md = os.path.join(skills_root, skill_dir, "SKILL.md")
            if os.path.isfile(skill_md):
                with open(skill_md, "r", encoding="utf-8", errors="ignore") as f:
                    tokens = estimate_tokens(f.read())
                system_total += tokens
                status = "OK"
                if tokens > BUDGETS["skill_file_ceiling"]:
                    status = f"OVER BUDGET (Ceiling: {BUDGETS['skill_file_ceiling']})"
                    warnings.append(f"{skill_dir}/SKILL.md ({tokens} tokens) exceeds ceiling.")
                print(f"  - {skill_dir:<28}: {tokens:>6} tokens  [{status}]")

    print("\n[3] BRAIN VAULT KNOWLEDGE SIZES:")
    brain_root = os.path.join(base_path, "Brain")
    brain_total = 0
    if os.path.exists(brain_root):
        for folder in sorted(os.listdir(brain_root)):
            folder_path = os.path.join(brain_root, folder)
            if not os.path.isdir(folder_path):
                continue
            folder_tokens = 0
            for root_dir, _, files in os.walk(folder_path):
                for fname in files:
                    if fname.endswith(".md"):
                        fpath = os.path.join(root_dir, fname)
                        with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                            folder_tokens += estimate_tokens(f.read())
            brain_total += folder_tokens
            print(f"  - {folder:<28}: {folder_tokens:>6} tokens")

    print("\n" + "=" * 60)
    print(f"System Layers (Instruction Set) : {system_total:>8} tokens")
    print(f"Brain Vault (Knowledge Base)    : {brain_total:>8} tokens")
    print("=" * 60)
    return warnings


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    warns = analyze_system_tokens(root)
    sys.exit(1 if warns else 0)
