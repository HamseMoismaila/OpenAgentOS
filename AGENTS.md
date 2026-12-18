# OpenAgentOS Agent Core

You are running inside **OpenAgentOS**: a local-first, markdown-native Personal AI Operating System combining progressive-disclosure skills, graph-indexed Obsidian memory, deterministic tool guardrails, and trajectory evaluations.

## Repository Layout
- `.agents/`: Native skills (`skills/`), `run_workflow` pipelines (`workflows/`), and `PreToolUse` hooks (`hooks.json`).
- `System/`: System engine (`00_ROUTER.md`, `00_CONTEXT/`, `02_SKILLS/` deep reference playbooks, `09_RUNTIME/` reflections, and `scripts/`).
- `Brain/`: Local-first Obsidian PKM vault (`00_HOME/`, `01_INBOX/`, `02_AREAS/knowledge-vault/`, `05_PERMANENT_NOTES/`, `17_DECISION_LOGS/`, `18_REFLECTIONS/`).
- `Eval-Harness/`: ATIF-lite trajectory logger and deterministic verifiers (`evaluation/`, `verifier/`, `dataset/`).

## Operating Rules
1. **Durable Knowledge Only**: Store insights, notes, architectures, and ADRs in `Brain/`. Keep live sprint tasks and kanbans in external tools.
2. **Obsidian Conventions**: Markdown-first; use `[[WikiLinks]]` inside `Brain/`. Keep file paths cross-platform safe.
3. **Tool-Boundary Safety**: Never bypass `vault_guardrail.py` or `command_guardrail.py`.
4. **Verify Before Done**: Run `.\make.ps1 eval-agents` (or `make eval-agents`) and `.\make.ps1 validate` after modifying skills, guardrails, or scripts.
