# OpenAgentOS

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen.svg)](#architecture)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A **local-first, zero-dependency Personal AI Operating System** that unifies your Obsidian Markdown second brain, progressive-disclosure agent skills, a read-only Model Context Protocol (MCP) memory server, `PreToolUse` tool-boundary guardrails, and ATIF-style trajectory evaluations.

---

## Why OpenAgentOS?

Most AI setups suffer from **context rot**, **duplicate prompts**, **unverified third-party MCP supply chains**, and **zero regression testing** when you edit a skill. OpenAgentOS solves this with four cleanly separated layers:

```mermaid
flowchart LR
    U["User Request"] --> R["AGENTS.md + System/00_ROUTER.md"]
    R --> S[".agents/skills/ (Progressive Disclosure)"]
    S --> W[".agents/workflows/ (Research, Review, Gardener, AFK Loop)"]
    S --> M["brain_memory_mcp.py (Semantic / Episodic / Procedural)"]
    M <--> B["Brain/ (Obsidian Markdown Vault)"]
    W --> H[".agents/hooks.json (Vault + Command Guardrails)"]
    H --> E["Eval-Harness (Trajectory & Counterfactual Evals)"]
    W --> L["System/09_RUNTIME/agent_reflections.md"]
    L --> D["distill_reflections.py (Skill & ADR Promotion)"]
```

---

## Key Features

- **Zero-Dependency Local Memory MCP (`System/scripts/brain_memory_mcp.py`)**
  - Pure Python stdlib JSON-RPC 2.0 stdio MCP server + CLI (`query_memory`, `get_note_graph`, `list_vault_health`, `read_memory_note`).
  - Indexes three distinct memory tiers: **Semantic** (`05_PERMANENT_NOTES/`, `17_DECISION_LOGS/`, `02_AREAS/knowledge-vault/`), **Episodic** (`18_REFLECTIONS/`, `09_RUNTIME/`), and **Procedural** (`.agents/skills/`, `.agents/workflows/`, `System/02_SKILLS/`).
- **Progressive-Disclosure Skills & Multi-Agent Workflows (`.agents/`)**
  - Modular skills (`ai-engineering`, `builder-projects`, `data-engineering`, `learning-research`, `vault-manager`, `daily-routine`) loaded only when needed.
  - Parallel workflows: `deep_research_to_vault`, `engineering_review_fanout`, `vault_gardener`, and test-gated `afk_test_loop`.
- **Tool-Boundary Guardrails (`.agents/hooks.json`)**
  - `vault_guardrail.py`: Enforces OneDrive/Windows-safe filenames, `[[WikiLinks]]` over relative `.md` links inside `Brain/`, and blocks accidental live Kanban boards.
  - `command_guardrail.py`: Blocks destructive git/filesystem commands (`git push --force`, `git reset --hard`, `rm -rf`) and prompts on unpinned MCP installs or secret reads.
- **Trajectory & Counterfactual Evals (`Eval-Harness/`)**
  - ATIF v2.0-lite trajectory logger (`trajectory.py`) + deterministic verifiers (`verify_skill_routing`, `verify_vault_guardrails`, `verify_counterfactual_resistance`, `verify_token_budget`).
- **Closed-Loop Reflection Distillation (`System/scripts/distill_reflections.py`)**
  - Parses `System/09_RUNTIME/agent_reflections.md` to surface recurring lessons as Skill updates and ADR candidates.

---

## Quick Start

### 1. Clone & Personalize
```bash
git clone https://github.com/HamseMoismaila/OpenAgentOS.git
cd OpenAgentOS
cp System/00_CONTEXT/IDENTITY_AND_GOALS.template.md System/00_CONTEXT/IDENTITY_AND_GOALS.md
```
Open `Brain/` as an **Obsidian Vault** (optional) and edit `System/00_CONTEXT/IDENTITY_AND_GOALS.md` with your goals and stack.

### 2. Run Validation, Memory Health & Evals

**Windows (PowerShell):**
```powershell
.\make.ps1 validate       # Validate vault structure & token budgets
.\make.ps1 eval-agents    # Run trajectory, guardrail & counterfactual evals
.\make.ps1 distill        # Distill agent reflections into Skill & ADR candidates
python System/scripts/brain_memory_mcp.py --cli health
```

**macOS / Linux (Make):**
```bash
make validate
make eval-agents
make distill
python3 System/scripts/brain_memory_mcp.py --cli health
```

### 3. Connect as a Local MCP Server
Point any MCP-compatible client (Antigravity, Claude Code, Cursor) to:
```json
{
  "mcpServers": {
    "openagentos-memory": {
      "command": "python",
      "args": ["System/scripts/brain_memory_mcp.py"]
    }
  }
}
```

---

## Repository Structure

```text
OpenAgentOS/
├── .agents/                    # Executable skills, run_workflow pipelines, PreToolUse hooks
│   ├── hooks.json
│   ├── scripts/                # vault_guardrail.py, command_guardrail.py
│   ├── skills/                 # Progressive-disclosure SKILL.md modules
│   └── workflows/              # deep_research, review_fanout, vault_gardener, afk_test_loop
├── System/                     # Engine configuration, playbooks, runtime & scripts
│   ├── 00_CONTEXT/             # Identity & goals template
│   ├── 00_ROUTER.md            # Intent-to-skill router
│   ├── 02_SKILLS/              # Deep engineering & research reference playbooks
│   ├── 09_RUNTIME/             # Continuous agent_reflections.md log
│   └── scripts/                # brain_memory_mcp.py, distill_reflections.py, validate_vault.py
├── Brain/                      # Obsidian PKM vault (long-term memory)
│   ├── 00_HOME/                # Dashboards & Maps of Content
│   ├── 01_INBOX/               # Raw captures awaiting triage
│   ├── 02_AREAS/knowledge-vault/
│   ├── 05_PERMANENT_NOTES/     # Atomic Zettelkasten notes
│   ├── 17_DECISION_LOGS/       # Architectural Decision Records (ADRs)
│   └── 18_REFLECTIONS/         # Reviews & retrospectives
├── Eval-Harness/               # Trajectory logging & deterministic regression evals
├── Makefile                    # macOS / Linux task runner
├── make.ps1                    # Windows PowerShell task runner
└── AGENTS.md                   # Core agent operating protocol
```

---

## License

MIT License — see [LICENSE](LICENSE).
