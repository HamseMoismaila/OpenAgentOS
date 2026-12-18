<div align="center">

# OpenAgentOS

**`OpenAgentOS` is an open-source Personal AI Operating System for augmenting humans using AI.**

It combines **Fabric-style composable Markdown patterns**, **progressive-disclosure agent skills**, a **zero-dependency Obsidian Memory MCP server**, **`PreToolUse` tool-boundary guardrails**, and **ATIF-lite trajectory evaluations**—all in pure Python stdlib.

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen.svg)](#zero-dependency-design)
[![MCP Compatible](https://img.shields.io/badge/MCP-stdio%20JSON--RPC%202.0-purple.svg)](#memory-mcp-server)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## What is it?

Since the rise of AI agents, most setups still suffer from four problems:

1. **Prompt & Context Rot**: Dumping giant prompts into every session degrades reasoning and burns tokens.
2. **Agent Amnesia**: Sessions forget your past decisions, preferences, and reflections.
3. **Unbounded Tool Risk**: Agents with shell or file access need hard boundaries at the tool layer, not just polite prompt rules.
4. **No Regression Testing**: Changing a skill or prompt without trajectory evals means you never know what broke.

**OpenAgentOS** solves this by treating AI workflows like Unix tools and software engineering:
- **Patterns (`patterns/`)** are single-purpose, pipeable Markdown prompts (`# IDENTITY and PURPOSE`, `# STEPS`, `# OUTPUT INSTRUCTIONS`).
- **Skills (`.agents/skills/`)** load only when matched by `System/00_ROUTER.md`.
- **Memory (`Brain/` + `brain_memory_mcp.py`)** indexes your local Obsidian vault into **Semantic**, **Episodic**, and **Procedural** tiers.
- **Guardrails & Evals (`.agents/hooks.json` + `Eval-Harness/`)** enforce safety at the tool boundary and regression-test every change.

---

## Quick Start

```bash
git clone https://github.com/HamseMoismaila/OpenAgentOS.git
cd OpenAgentOS
cp System/00_CONTEXT/IDENTITY_AND_GOALS.template.md System/00_CONTEXT/IDENTITY_AND_GOALS.md
```

### Use the Unified CLI (`openagentos.py`)

```bash
# List available Fabric-style patterns
python openagentos.py --list-patterns

# Pipe any note or stdin through a pattern
cat Brain/05_PERMANENT_NOTES/Model_Context_Protocol_MCP.md | python openagentos.py -p extract_wisdom

# Query your Brain vault across semantic, episodic, or procedural memory
python openagentos.py --query "MCP" --tier semantic

# Check vault health (01_INBOX, orphan notes, stale notes)
python openagentos.py --health

# Run trajectory, guardrail & counterfactual regression evals
python openagentos.py --eval

# Distill agent reflections into Skill & ADR promotion candidates
python openagentos.py --distill
```

**Or use the task runners:**
- **Windows (PowerShell):** `.\make.ps1 validate`, `.\make.ps1 eval-agents`, `.\make.ps1 distill`, `.\make.ps1 health`, `.\make.ps1 clean`
- **macOS / Linux (Make):** `make validate`, `make eval-agents`, `make distill`, `make health`, `make clean`

---

## Patterns (`patterns/`)

Just like [Fabric](https://github.com/danielmiessler/Fabric), patterns are plain Markdown files organized by task:

```text
patterns/
├── extract_wisdom/system.md        # Extract SUMMARY, IDEAS, INSIGHTS, QUOTES, HABITS & [[WikiLinks]]
├── create_adr/system.md            # Turn design discussions into Architectural Decision Records
├── distill_atomic_note/system.md   # Distill one concept into an evergreen Zettelkasten note
├── review_architecture/system.md   # Severity-ranked security, correctness & cost review
└── summarize_research/system.md    # Citation-grounded research brief with vault placement
```

Every pattern follows a uniform, human-editable structure:
1. `# IDENTITY and PURPOSE`
2. `# STEPS`
3. `# OUTPUT INSTRUCTIONS`
4. `# INPUT`

---

## Architecture

```mermaid
flowchart TB
    User["User Intent / Stdin"] --> CLI["openagentos.py / AGENTS.md + System/00_ROUTER.md"]
    CLI --> Patterns["patterns/ (Composable Pipe Prompts)"]
    CLI --> Skills[".agents/skills/ (Progressive-Disclosure SKILL.md)"]
    Skills --> Workflows[".agents/workflows/ (Parallel & Test-Gated Pipelines)"]
    Skills --> MCP["brain_memory_mcp.py (Local Read-Only MCP)"]
    MCP <-->|"Semantic / Episodic / Procedural"| Brain["Brain/ (Obsidian Markdown Vault)"]
    Workflows --> Hooks[".agents/hooks.json (PreToolUse Guardrails)"]
    Hooks -->|"allow / ask / deny"| Runtime["Filesystem & Shell Execution"]
    Runtime --> Evals["Eval-Harness (ATIF-Lite Trajectories & Verifiers)"]
    Workflows --> Log["System/09_RUNTIME/agent_reflections.md"]
    Log -->|"--distill"| Skills
    Log -->|"ADR Candidates"| Brain
```

### 1. Memory MCP Server (`System/scripts/brain_memory_mcp.py`)
A **zero-dependency JSON-RPC 2.0 MCP server** over stdio indexing three cognitive memory tiers using BM25-style scoring + `[[WikiLink]]` backlink centrality:

- **Semantic**: `Brain/05_PERMANENT_NOTES/`, `17_DECISION_LOGS/`, `02_AREAS/knowledge-vault/`
- **Episodic**: `Brain/18_REFLECTIONS/`, `System/09_RUNTIME/`
- **Procedural**: `.agents/skills/`, `.agents/workflows/`, `System/02_SKILLS/`

Connect it to any MCP client (Antigravity, Claude Code, Cursor):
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

| MCP Tool | Purpose |
|---|---|
| `query_memory` | Search across `semantic`, `episodic`, `procedural`, or `all` tiers. |
| `get_note_graph` | Return outgoing `[[WikiLinks]]` and incoming backlinks for any note. |
| `list_vault_health` | Report `01_INBOX/` pending captures, orphan permanent notes, and stale notes. |
| `read_memory_note` | Path-traversal-guarded read of any Markdown note inside the repo. |

### 2. Multi-Agent Workflows (`.agents/workflows/`)
- `deep_research_to_vault` — 3 parallel research agents + frontier synthesizer generating `[[WikiLinks]]` candidates.
- `engineering_review_fanout` — 3 parallel specialist reviewers (Correctness, Security, Data/Cost/Performance).
- `vault_gardener` — 3 parallel agents triaging `01_INBOX/`, weaving orphan notes, and flagging stale/contradicting notes.
- `afk_test_loop` — Plan-and-Execute contract + test-gated implementation loop (`TESTS_PASS` vs `BLOCKED`).

### 3. `PreToolUse` Tool-Boundary Guardrails (`.agents/hooks.json`)
- **Vault Guardrail (`.agents/scripts/vault_guardrail.py`)**: Enforces `[[WikiLinks]]` (blocks relative `.md` links), OneDrive/Windows-safe paths, and warns on live Kanban boards inside `Brain/`.
- **Command Guardrail (`.agents/scripts/command_guardrail.py`)**: Blocks `git push --force`, `git reset --hard`, `rm -rf`, and `Brain/` deletions; prompts (`ask`) on unpinned `npx`/MCP installs, `curl|sh`/`irm|iex` pipes, and `.env`/credential reads.

### 4. Trajectory & Counterfactual Evals (`Eval-Harness/`)
- **ATIF-Lite Trajectory Logger (`Eval-Harness/evaluation/trajectory.py`)**: Logs each step (`role`, `action_type`, `target`, `tokens_est`, `latency_ms`).
- **Deterministic Verifiers (`Eval-Harness/verifier/verifiers.py`)**: `verify_skill_routing`, `verify_vault_guardrails`, `verify_counterfactual_resistance` (against `counterfactual_dataset.json`), and `verify_token_budget`.

---

## Zero-Dependency Design

All core runtime, MCP, guardrail, distillation, and evaluation scripts run on **pure Python 3.10+ standard library**—eliminating third-party MCP supply-chain risk.

---

## Repository Structure

```text
OpenAgentOS/
├── openagentos.py              # Unified Fabric-style CLI (patterns, memory, evals, distill)
├── patterns/                   # Composable Markdown patterns (extract_wisdom, create_adr, ...)
├── .agents/                    # Progressive skills, run_workflow pipelines & PreToolUse hooks
├── System/                     # Router, context template, deep playbooks, runtime & scripts
├── Brain/                      # Obsidian PKM vault (semantic, episodic & template tiers)
├── Eval-Harness/               # ATIF-lite trajectory logger & deterministic verifiers
├── Makefile                    # macOS / Linux task runner
├── make.ps1                    # Windows PowerShell task runner
├── AGENTS.md                   # Core agent operating protocol
└── LICENSE                     # MIT License
```

---

## Ecosystem & Related Projects

| Project | Focus |
|---|---|
| [`danielmiessler/LifeOS`](https://github.com/danielmiessler/LifeOS) & [`Fabric`](https://github.com/danielmiessler/Fabric) | Personal AI Infrastructure (`TELOS` identity/goals + composable pattern philosophy) |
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
