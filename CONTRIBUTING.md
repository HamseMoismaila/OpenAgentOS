# Contributing to OpenAgentOS

Thank you for helping improve **OpenAgentOS**! Contributions of new patterns, skills, guardrails, and evaluation cases are welcome.

## Ways to Contribute

### 1. Add a New Pattern (`patterns/`)
1. Create a folder `patterns/<snake_case_name>/system.md`.
2. Follow the standard 4-section format:
   - `# IDENTITY and PURPOSE`
   - `# STEPS`
   - `# OUTPUT INSTRUCTIONS`
   - `# INPUT` (`INPUT:`)
3. Verify it appears in `python openagentos.py --list-patterns`.

### 2. Add a New Progressive Skill (`.agents/skills/`)
1. Create `.agents/skills/<kebab-case-name>/SKILL.md` with YAML frontmatter (`name`, `description`).
2. Keep it concise (under `2,500` tokens) and register its intent mapping in `System/00_ROUTER.md`.

### 3. Add a Trajectory Eval (`Eval-Harness/`)
1. Add routing test cases to `Eval-Harness/dataset/routing_evals.json` or verifiers in `Eval-Harness/verifier/verifiers.py`.
2. Run all checks before opening a PR:
   ```bash
   python3 System/scripts/validate_vault.py
   python3 Eval-Harness/evaluation/run_evals.py
   python3 Eval-Harness/evaluation/run_llm_benchmark.py --dry-run --limit 5
   ```

## Design Rules
- **Zero third-party runtime dependencies**: Core scripts must run on Python 3.10+ standard library only.
- **No personal data**: Never commit private notes, API keys, or `.env` files.
- **Obsidian conventions**: Use `[[WikiLinks]]` inside `Brain/` prose.
