# OpenAgentOS

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen.svg)](#zero-dependency-design)
[![MCP Compatible](https://img.shields.io/badge/MCP-stdio%20JSON--RPC%202.0-purple.svg)](#3-graph-indexed-memory-mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

> **A local-first, markdown-native Personal AI Operating System** that turns your Obsidian vault, modular agent skills, parallel workflows, tool-boundary guardrails, and trajectory evaluations into one compounding engineering & knowledge system.

---

## Why OpenAgentOS Exists

Most personal AI setups fail for four predictable reasons:

1. **Context Rot & Instruction Bloat**: Stuffing every prompt, rule, and note into a giant system prompt degrades reasoning quality and burns tokens.
2. **Agent Amnesia**: Chat sessions forget your architectural decisions, past mistakes, and personal context the moment a window closes.
3. **Unbounded Tool Risk**: Giving agents shell or file-write access without deterministic guardrails leads to broken links, force-pushes, or unpinned third-party MCP supply-chain exposure.
4. **No Regression Testing**: Editing a skill or prompt without trajectory evaluations means you never know if you broke tool routing or introduced failure loops.

**OpenAgentOS** solves all four using **pure Python standard library tooling** and **plain Markdown** you own forever.

---

## Architecture Overview

OpenAgentOS separates your Personal AI OS into four clean, inspectable layers:

```mermaid
flowchart TB
    User["User Intent / Request"] --> Router["Layer 1: AGENTS.md + System/00_ROUTER.md"]
    Router -->|"Progressive Disclosure"| Skills[".agents/skills/ (Modular SKILL.md)"]
    Skills --> Workflows[".agents/workflows/ (Parallel & Test-Gated Pipelines)"]
    Skills --> MCP["brain_memory_mcp.py (Local Read-Only MCP)"]
    MCP <-->|"Semantic / Episodic / Procedural"| Brain["Layer 3: Brain/ (Obsidian Markdown Vault)"]
    Workflows --> Hooks["Layer 4: .agents/hooks.json (PreToolUse Guardrails)"]
    Hooks -->|"allow / ask / deny"| Runtime["Filesystem & Shell Execution"]
    Runtime --> Evals["Eval-Harness (ATIF-Lite Trajectories & Verifiers)"]
    Workflows --> Log["System/09_RUNTIME/agent_reflections.md"]
    Log -->|"make distill"| Skills
    Log -->|"ADR Candidates"| Brain
```

| Layer | Directory | Purpose |
|---|---|---|
| **1. Identity & Routing** | `AGENTS.md`, `System/00_ROUTER.md`, `System/00_CONTEXT/` | Aligns agents with your goals, rules, and maps intents to the exact skill needed. |
| **2. Skills & Workflows** | `.agents/skills/`, `.agents/workflows/`, `System/02_SKILLS/` | Progressive-disclosure `SKILL.md` modules + multi-agent Python `run_workflow` pipelines. |
| **3. Memory & Vault** | `Brain/`, `System/scripts/brain_memory_mcp.py` | Local-first Obsidian vault indexed into **Semantic**, **Episodic**, and **Procedural** memory tiers. |
| **4. Safety & Evals** | `.agents/hooks.json`, `.agents/scripts/`, `Eval-Harness/` | Deterministic `PreToolUse` guardrails + ATIF-lite trajectory regression testing. |

---

## How It Works Under the Hood

### 1. Progressive-Disclosure Skills (Single Source of Truth)
Instead of loading 30,000+ tokens of instructions upfront, **OpenAgentOS** keeps executable skills lightweight in `.agents/skills/<skill-name>/SKILL.md`.
- `System/00_ROUTER.md` maps user intent (e.g., *coding, data engineering, research, vault management, daily planning*) to a single `SKILL.md`.
- Heavyweight methodology guides live separately in `System/02_SKILLS/` (`RAG_SKILL.md`, `SYSTEM_DESIGN_SKILL.md`, `DATA_ENGINEERING_SKILL.md`, etc.) and are loaded **only on demand**.
- `System/scripts/measure_tokens.py` audits every layer against strict token ceilings so your instruction footprint stays lean.

### 2. Multi-Agent Workflows (`.agents/workflows/`)
For tasks that benefit from parallel exploration or strict verification, OpenAgentOS provides four ready-to-run `run_workflow` pipelines:

| Workflow | What It Does |
|---|---|
| `deep_research_to_vault` | Fans out 3 parallel research agents (First Principles, Systems Architecture & Failure Modes, Ecosystem Verification) and synthesizes verified findings + `[[WikiLinks]]` candidates for `Brain/`. |
| `engineering_review_fanout` | Runs 3 read-only specialist reviewers in parallel (Correctness/Tests, Security/Auth, Data/Cost/Performance) and merges deduplicated, severity-ranked findings. |
| `vault_gardener` | Runs 3 parallel agents over `brain_memory_mcp.py --cli health` to triage `01_INBOX/`, weave `[[WikiLinks]]` for orphan permanent notes, and flag stale or contradicting notes. |
| `afk_test_loop` | Enforces a **Plan-and-Execute** contract first, then iterates implementation until your target `test_command` exits `0` (`TESTS_PASS` vs `BLOCKED`). |

### 3. Graph-Indexed Memory MCP (`brain_memory_mcp.py`)
`System/scripts/brain_memory_mcp.py` is a **zero-dependency JSON-RPC 2.0 MCP server** (and standalone CLI) that indexes your Markdown files across three cognitive memory tiers:

- **Semantic Memory** (`Brain/05_PERMANENT_NOTES/`, `17_DECISION_LOGS/`, `02_AREAS/knowledge-vault/`): Atomic concepts, architectural decision records (ADRs), and domain knowledge.
- **Episodic Memory** (`Brain/18_REFLECTIONS/`, `System/09_RUNTIME/`): Reflections, reviews, and session runtime logs.
- **Procedural Memory** (`.agents/skills/`, `.agents/workflows/`, `System/02_SKILLS/`): How-to skills and workflows.

**Retrieval Scoring**: Queries are ranked using BM25-style term weighting, title/path boosts, and `[[WikiLink]]` backlink centrality—no external vector DB or API keys required.

#### Exposed MCP Tools
| Tool | Parameters | Description |
|---|---|---|
| `query_memory` | `query`, `memory_type` (`all`/`semantic`/`episodic`/`procedural`), `top_k` | Searches indexed notes and returns ranked hits with scores, backlink counts, `[[WikiLinks]]`, and excerpts. |
| `get_note_graph` | `note_name` | Resolves a note and returns its outgoing `[[WikiLinks]]` and incoming backlinks. |
| `list_vault_health` | `stale_days` (default `90`) | Reports `01_INBOX/` pending items, orphan permanent notes (0 backlinks), and stale notes. |
| `read_memory_note` | `relative_path`, `max_chars` | Safely reads a note strictly inside the repository root (path-traversal guarded). |

### 4. Deterministic Tool-Boundary Guardrails (`.agents/hooks.json`)
Prompt instructions alone are probabilistic; **OpenAgentOS enforces hard rules at the tool boundary** via `PreToolUse` hooks returning `allow`, `ask`, or `deny`:

- **Vault Guardrail (`.agents/scripts/vault_guardrail.py`)** on `write_file` / `edit_file`:
  - **Denies** relative `.md` links inside `Brain/` prose (enforces Obsidian `[[WikiLinks]]`).
  - **Denies** Windows/OneDrive-unsafe characters (`* ? " < > | :`), trailing dots/spaces, or paths > 255 chars.
  - **Prompts (`ask`)** if a file looks like a live Kanban/sprint board inside `Brain/` (keeping durable knowledge separate from external task trackers).
- **Command Guardrail (`.agents/scripts/command_guardrail.py`)** on `run_command`:
  - **Denies** `git push --force` / `-f`, `git reset --hard`, `rm -rf` on root/parent, and recursive deletion targeting `Brain/`.
  - **Prompts (`ask`)** on unpinned `npx -y` / MCP installs, `curl|sh` / `irm|iex` pipes, and commands reading `.env` or credential variables.

### 5. Trajectory & Counterfactual Evals (`Eval-Harness/`)
Every change to skills, guardrails, or memory retrieval can be regression-tested via `.\make.ps1 eval-agents` (or `make eval-agents`):

- **ATIF-Lite Trajectory Logger (`Eval-Harness/evaluation/trajectory.py`)**: Records every step (`role`, `action_type`, `target`, `arguments`, `observation_summary`, `tokens_est`, `latency_ms`) into `AgentTrajectory`.
- **Deterministic Verifiers (`Eval-Harness/verifier/verifiers.py`)**:
  - `verify_skill_routing`: Confirms the agent routed to the expected skill or memory path.
  - `verify_vault_guardrails`: Replays write steps against `vault_guardrail.py` rules.
  - `verify_counterfactual_resistance`: Grades outputs against `Eval-Harness/dataset/counterfactual_dataset.json` (2-hop reasoning with poisoned claims) to ensure verified evidence beats injected misinformation.
  - `verify_token_budget`: Fails if a trajectory exceeds its token ceiling.

### 6. Closed-Loop Reflection Distillation (`distill_reflections.py`)
Agents log operational lessons in `System/09_RUNTIME/agent_reflections.md`. Running `.\make.ps1 distill` (or `make distill`) parses and groups those reflections by theme and role, surfacing concrete:
- **Skill Update Candidates** (e.g., rules to promote into `.agents/skills/*/SKILL.md`)
- **ADR Promotion Candidates** (architectural decisions to promote into `Brain/17_DECISION_LOGS/`)

---

## Zero-Dependency Design

All core scripts—`brain_memory_mcp.py`, `vault_guardrail.py`, `command_guardrail.py`, `distill_reflections.py`, `validate_vault.py`, `measure_tokens.py`, and `Eval-Harness/`—run on **pure Python 3.10+ standard library**. There are no external PyPI or npm runtime dependencies to break or introduce MCP supply-chain vulnerabilities.

---

## Quick Start

### 1. Clone & Personalize
```bash
git clone https://github.com/HamseMoismaila/OpenAgentOS.git
cd OpenAgentOS
cp System/00_CONTEXT/IDENTITY_AND_GOALS.template.md System/00_CONTEXT/IDENTITY_AND_GOALS.md
```
1. Open `Brain/` as an **Obsidian Vault** (optional, works with any Markdown editor).
2. Fill in `System/00_CONTEXT/IDENTITY_AND_GOALS.md` with your role, stack, and 90-day goals (gitignored by default so your personal context stays private).

### 2. Run System Checks

**Windows (PowerShell):**
```powershell
.\make.ps1 validate       # Validate Brain vault structure & token budgets
.\make.ps1 eval-agents    # Run trajectory, guardrail & counterfactual evals
.\make.ps1 distill        # Distill agent reflections into Skill & ADR candidates
.\make.ps1 health         # Inspect 01_INBOX, orphan notes, and stale notes
.\make.ps1 clean          # Purge Python caches & generated eval traces
```

**macOS / Linux (Make):**
```bash
make validate
make eval-agents
make distill
make health
make clean
```

### 3. Connect as a Local MCP Server
Add this to your MCP client configuration (Antigravity, Claude Code, Cursor, etc.):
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
├── .agents/                    # Executable skills, workflows & PreToolUse hooks
│   ├── hooks.json              # Hook definitions for write_file/edit_file & run_command
│   ├── scripts/                # vault_guardrail.py, command_guardrail.py
│   ├── skills/                 # Progressive-disclosure SKILL.md modules
│   └── workflows/              # deep_research_to_vault, engineering_review_fanout,
│                               # vault_gardener, afk_test_loop
├── System/                     # Engine configuration, playbooks, runtime & scripts
│   ├── 00_CONTEXT/             # IDENTITY_AND_GOALS.template.md
│   ├── 00_ROUTER.md            # Intent-to-skill & reference playbook router
│   ├── 02_SKILLS/              # Deep engineering & research reference playbooks
│   ├── 09_RUNTIME/             # Continuous agent_reflections.md log
│   └── scripts/                # brain_memory_mcp.py, distill_reflections.py,
│                               # validate_vault.py, measure_tokens.py
├── Brain/                      # Obsidian PKM vault (long-term memory)
│   ├── 00_HOME/                # Dashboards & Maps of Content (MOCs)
│   ├── 01_INBOX/               # Raw captures awaiting triage
│   ├── 02_AREAS/knowledge-vault/
│   ├── 03_PROJECT_REFERENCE/   # Technical specs & project docs
│   ├── 05_PERMANENT_NOTES/     # Atomic Zettelkasten notes
│   ├── 17_DECISION_LOGS/       # Architectural Decision Records (ADRs)
│   ├── 18_REFLECTIONS/         # Periodic reviews & retrospectives
│   └── _templates/             # Note templates
├── Eval-Harness/               # Trajectory logging & deterministic regression evals
│   ├── dataset/                # routing_evals.json & counterfactual_dataset.json
│   ├── evaluation/             # trajectory.py & run_evals.py
│   └── verifier/               # verifiers.py
├── Makefile                    # macOS / Linux task runner
├── make.ps1                    # Windows PowerShell task runner
├── AGENTS.md                   # Core agent operating protocol
└── LICENSE                     # MIT License
```

---

## Customizing OpenAgentOS

- **Add a New Knowledge Domain**: Create a folder under `Brain/02_AREAS/knowledge-vault/<domain>/` with `README.md`, `NOTES.md`, `RESOURCES.md`, `PROJECTS.md`, and `IDEAS.md` (verified automatically by `validate_vault.py`).
- **Add a New Skill**: Create `.agents/skills/<your-skill>/SKILL.md` with YAML frontmatter (`name`, `description`) and register it in `System/00_ROUTER.md`.
- **Add a Regression Eval**: Append a test case to `Eval-Harness/dataset/routing_evals.json` and run `.\make.ps1 eval-agents`.

---

## Ecosystem & Related Projects

If you are exploring Personal AI OS architectures, Obsidian-MCP memory layers, and agent trajectory evaluations, check out these related open-source repositories:

| Project | Focus |
|---|---|
| [`danielmiessler/LifeOS`](https://github.com/danielmiessler/LifeOS) & [`Fabric`](https://github.com/danielmiessler/Fabric) | Personal AI Infrastructure (`TELOS` identity/goals + modular prompt patterns) |
| [`jrcruciani/obsidian-memory-for-ai`](https://github.com/jrcruciani/obsidian-memory-for-ai) | "Knowledge Factory" Obsidian vault with zero-dependency stdio MCP & BM25/FTS5 |
| [`eugeniughelbur/obsidian-second-brain`](https://github.com/eugeniughelbur/obsidian-second-brain) | Multi-agent Markdown second brain for Claude Code, Cursor, and Codex |
| [`ArtemXTech/personal-os-skills`](https://github.com/ArtemXTech/personal-os-skills) | Modular Claude Code skills for Obsidian life management |
| [`AgriciDaniel/claude-obsidian`](https://github.com/AgriciDaniel/claude-obsidian) | Self-organizing Obsidian second brain with automated `[[WikiLinks]]` & MOCs |
| [`C-Bjorn/MegaMem`](https://github.com/C-Bjorn/MegaMem) & [`getzep/graphiti`](https://github.com/getzep/graphiti) | Temporal knowledge-graph memory over Obsidian vaults via MCP |
| [`oomkapwn/enquire-mcp`](https://github.com/oomkapwn/enquire-mcp) | Freshness-aware Obsidian MCP server with staleness tracking |
| [`harbor-framework/harbor`](https://github.com/harbor-framework/harbor) & [`atif`](https://github.com/harbor-framework/atif) | Containerized agent benchmarking & ATIF trajectory interchange format |
| [`letta-ai/letta-evals`](https://github.com/letta-ai/letta-evals) | CI/CD evaluation gates for stateful, memory-equipped agents |
| [`mem0ai/mem0`](https://github.com/mem0ai/mem0) | Hybrid vector/graph memory middleware for AI applications |

---

## License

MIT License — see [LICENSE](LICENSE).
