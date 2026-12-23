<div align="center">

# OpenAgentOS

**`OpenAgentOS` is an open-source Personal AI Operating System for augmenting humans using AI.**

It combines **Fabric-style composable Markdown patterns**, **progressive-disclosure agent skills**, a **zero-dependency Obsidian Memory MCP server**, **`PreToolUse` tool-boundary guardrails**, and **ATIF-lite trajectory evaluations**—all in pure Python stdlib.

[![CI](https://github.com/HamseMoismaila/OpenAgentOS/actions/workflows/ci.yml/badge.svg)](https://github.com/HamseMoismaila/OpenAgentOS/actions/workflows/ci.yml)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Zero Dependencies](https://img.shields.io/badge/dependencies-stdlib%20only-brightgreen.svg)](#zero-dependency-design)
[![MCP Compatible](https://img.shields.io/badge/MCP-stdio%20JSON--RPC%202.0-purple.svg)](#4-memory-mcp-server-internals)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![M8ven Score](https://m8ven.ai/badge/mcp/hamsemoismaila-openagentos-sxjhcu?v=e8e629e452f01bfc786ae138697c64d8)](https://m8ven.ai/mcp/hamsemoismaila-openagentos-sxjhcu?s=readme)

</div>

---

## 60-Second Terminal Preview

```text
$ python openagentos.py --list-patterns
create_adr
distill_atomic_note
extract_wisdom
review_architecture
summarize_research

$ python openagentos.py --eval
============================================================
        Eval-Harness TRAJECTORY EVAL REPORT
============================================================
[PASS] (memory_routing  ) mem-semantic-mcp
[PASS] (memory_routing  ) mem-semantic-adr
[PASS] (memory_routing  ) mem-procedural-vault
[PASS] (memory_routing  ) mem-episodic-reflection
[PASS] (vault_guardrails) guard-valid-wikilink
[PASS] (vault_guardrails) guard-block-relative-md
[PASS] (vault_guardrails) guard-block-onedrive-char
[PASS] (vault_guardrails) guard-block-kanban
[PASS] (counterfactual  ) cf-verifier-and-dataset
------------------------------------------------------------
Summary: 9/9 evals passed.
```

---

## Table of Contents

- [Why OpenAgentOS?](#why-openagentos)
- [Architecture](#architecture)
- [Quick Start & Setup](#quick-start--setup)
- [1. Unified CLI & Piping (`openagentos.py`)](#1-unified-cli--piping-openagentospy)
- [2. Patterns (`patterns/`)](#2-patterns-patterns)
- [3. Progressive-Disclosure Skills & Workflows (`.agents/`)](#3-progressive-disclosure-skills--workflows-agents)
- [4. Memory MCP Server Internals (`brain_memory_mcp.py`)](#4-memory-mcp-server-internals-brain_memory_mcppy)
- [5. Tool-Boundary Guardrails (`.agents/hooks.json`)](#5-tool-boundary-guardrails-agentshooksjson)
- [6. Trajectory & Counterfactual Evals (`Eval-Harness/`)](#6-trajectory--counterfactual-evals-eval-harness)
- [7. Closed-Loop Reflection Distillation](#7-closed-loop-reflection-distillation)
- [Zero-Dependency Design](#zero-dependency-design)
- [Repository Structure](#repository-structure)
- [Ecosystem & Related Projects](#ecosystem--related-projects)
- [License](#license)

---

## Why OpenAgentOS?

Most personal AI setups fail for four predictable engineering reasons:

1. **Prompt & Context Rot**: Dumping every rule, note, and playbook into a giant system prompt degrades reasoning quality and wastes tokens.
2. **Agent Amnesia**: Chat sessions forget your architectural decisions, past mistakes, and personal context as soon as a window closes.
3. **Unbounded Tool Risk**: Prompt instructions alone cannot stop an agent from running `git push --force`, breaking Obsidian links, or pulling unpinned third-party MCP packages.
4. **No Regression Testing**: Editing a skill or prompt without trajectory evaluations means you never know if you broke tool routing or introduced failure loops.

**OpenAgentOS** solves all four using **plain Markdown** you own forever and **zero-dependency Python stdlib** scripts.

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

---

## Quick Start & Setup

### 1. Clone & Initialize Personal Context
```bash
git clone https://github.com/HamseMoismaila/OpenAgentOS.git
cd OpenAgentOS
cp System/00_CONTEXT/IDENTITY_AND_GOALS.template.md System/00_CONTEXT/IDENTITY_AND_GOALS.md
```
- Edit `System/00_CONTEXT/IDENTITY_AND_GOALS.md` with your role, stack, and 90-day goals (`IDENTITY_AND_GOALS.md` is gitignored by default so your private context never leaks).
- Optionally open `Brain/` as an **Obsidian Vault** to browse your `[[WikiLinks]]` graph visually.

### 2. Verify Everything Works
**Windows (PowerShell):**
```powershell
.\make.ps1 validate       # Validate Brain vault structure & token ceilings
.\make.ps1 eval-agents    # Run trajectory, guardrail & counterfactual evals
.\make.ps1 health         # Inspect 01_INBOX, orphan notes, and stale notes
.\make.ps1 distill        # Distill agent reflections into Skill & ADR candidates
```

**macOS / Linux (Make):**
```bash
make validate
make eval-agents
make distill
make health
```

---

## 1. Unified CLI & Piping (`openagentos.py`)

`openagentos.py` provides a single Fabric-style entrypoint for patterns, memory retrieval, vault health, evals, and reflection distillation:

| Flag | Example | What It Does |
|---|---|---|
| `-l`, `--list-patterns` | `python openagentos.py -l` | Lists all available patterns in `patterns/`. |
| `-p`, `--pattern <name>` | `cat note.md \| python openagentos.py -p extract_wisdom --run --save` | Composes `patterns/<name>/system.md` with stdin; `--run` executes via Ollama/Gemini/OpenAI/Anthropic and `--save` writes to `Brain/01_INBOX/`. |
| `-q`, `--query <text>` | `python openagentos.py -q "MCP" --tier semantic --embeddings` | Queries `Brain/` + `System/` + `.agents/` using BM25 + `[[WikiLink]]` centrality (plus optional local Ollama embeddings). |
| `--tier` | `--tier semantic \| episodic \| procedural \| all` | Scopes `--query` to a specific memory tier. |
| `--health` | `python openagentos.py --health` | Lists `01_INBOX/` pending files, orphan permanent notes, and stale notes. |
| `--eval` | `python openagentos.py --eval` | Runs `Eval-Harness/evaluation/run_evals.py`. |
| `--benchmark` | `python openagentos.py --benchmark --dry-run` | Runs live or dry-run counterfactual poisoning-resistance benchmark (`run_llm_benchmark.py`). |
| `--distill` | `python openagentos.py --distill` | Runs `System/scripts/distill_reflections.py`. |

### Chaining Example (Unix / PowerShell)
```bash
# Pipe any research note through extract_wisdom into your favorite LLM CLI
cat Brain/05_PERMANENT_NOTES/Model_Context_Protocol_MCP.md | python openagentos.py -p extract_wisdom | pbcopy
```

---

## 2. Patterns (`patterns/`)

Inspired by [Fabric](https://github.com/danielmiessler/Fabric), patterns are single-purpose, human-readable Markdown prompts stored under `patterns/<name>/system.md`:

| Pattern | Purpose |
|---|---|
| `extract_wisdom` | Extracts `SUMMARY`, `IDEAS`, `INSIGHTS`, `QUOTES`, `HABITS`, `REFERENCES`, and `[[WikiLinks]]`. |
| `create_adr` | Converts design discussions into structured Architectural Decision Records for `Brain/17_DECISION_LOGS/`. |
| `distill_atomic_note` | Distills a single concept into an evergreen Zettelkasten note for `Brain/05_PERMANENT_NOTES/`. |
| `review_architecture` | Audits code or system designs with severity-ranked (`CRITICAL`–`LOW`) findings. |
| `summarize_research` | Produces a citation-grounded brief with limitations and `Brain/` placement suggestions. |

### Authoring a Custom Pattern
Create `patterns/my_pattern/system.md` using the four-section convention:
```markdown
# IDENTITY and PURPOSE
You are a ...

# STEPS
1. ...

# OUTPUT INSTRUCTIONS
- ...

# INPUT
INPUT:
```
It is immediately discovered by `python openagentos.py --list-patterns`.

---

## 3. Progressive-Disclosure Skills & Workflows (`.agents/`)

### Native Skills (`.agents/skills/`)
Instead of loading all instructions into every conversation, `System/00_ROUTER.md` routes user intents to lightweight `SKILL.md` modules:
- `ai-engineering` — Agent harnesses, RAG, evals, and model routing
- `builder-projects` — PRDs, MVP scoping, architecture, code review, refactoring
- `data-engineering` — Dimensional modeling, pipelines, dbt/SQL, observability
- `learning-research` — First-principles roadmaps, active recall, literature reviews
- `vault-manager` — Obsidian vault hygiene, capture triage, and token budgets
- `daily-routine` — Morning kickoffs, deep-work blocks, and evening reviews

Deep methodology playbooks live separately in `System/02_SKILLS/` (`RAG_SKILL.md`, `SYSTEM_DESIGN_SKILL.md`, `DATA_ENGINEERING_SKILL.md`, `DEBUGGING_SKILL.md`, `MLOPS_SKILL.md`, etc.) and are read **only on demand**.

### Multi-Agent Workflows (`.agents/workflows/`)
| Workflow | Pattern | Output |
|---|---|---|
| `deep_research_to_vault` | 3 parallel researchers + synthesizer | Verified executive brief + atomic `[[WikiLinks]]` candidates |
| `engineering_review_fanout` | 3 parallel reviewers (Correctness, Security, Data/Cost) | Deduplicated, severity-ranked review report |
| `vault_gardener` | 3 parallel gardeners over `brain_memory_mcp.py --cli health` | Inbox triage, orphan link weaving, staleness/conflict report |
| `afk_test_loop` | Plan Contract → Execute → Test Gate | `TESTS_PASS` (only if `test_command` exits `0`) or `BLOCKED` |

---

## 4. Memory MCP Server Internals (`brain_memory_mcp.py`)

`System/scripts/brain_memory_mcp.py` implements a **read-only JSON-RPC 2.0 MCP server** over stdio (plus `--cli` mode) with **zero external dependencies**.

### Cognitive Memory Tiers
| Tier | Indexed Directories | Purpose |
|---|---|---|
| **Semantic** | `Brain/05_PERMANENT_NOTES/`, `Brain/17_DECISION_LOGS/`, `Brain/02_AREAS/knowledge-vault/` | Evergreen concepts, ADRs, and structured domain notes |
| **Episodic** | `Brain/18_REFLECTIONS/`, `System/09_RUNTIME/` | Reviews, retrospectives, and operational runtime logs |
| **Procedural** | `.agents/skills/`, `.agents/workflows/`, `System/02_SKILLS/`, `System/03_WORKFLOWS/` | Executable skills, workflows, and playbooks |

### Retrieval & Graph Scoring
1. **Tokenization & BM25-style TF-IDF** across all indexed Markdown files.
2. **Title & Path Boost**: Matches in `# Title` (`1.35x`) and relative path (`1.15x`) rank higher.
3. **Graph Centrality Boost**: Notes referenced by more `[[WikiLinks]]` across the vault receive up to a `1.25x` backlink boost.

### MCP Client Configuration
Add to Antigravity, Claude Code, or Cursor MCP settings:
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

### MCP Tools Reference
- `query_memory(query, memory_type="all", top_k=5)` — Ranked search across tiers with excerpts and `[[WikiLinks]]`.
- `get_note_graph(note_name)` — Outgoing `[[WikiLinks]]` and incoming backlinks for any note.
- `list_vault_health(stale_days=90)` — Pending `01_INBOX/` items, orphan permanent notes, and stale notes.
- `read_memory_note(relative_path, max_chars=4000)` — Path-traversal-guarded read strictly within the repo root.

---

## 5. Tool-Boundary Guardrails (`.agents/hooks.json`)

Prompt rules are probabilistic; **`PreToolUse` hooks are deterministic**. Every tool call matching `write_file|edit_file` or `run_command` is evaluated before execution:

| Hook Script | Matcher | `deny` (Hard Block) | `ask` (User Confirmation) |
|---|---|---|---|
| `vault_guardrail.py` | `write_file\|edit_file` | Relative `.md` links in `Brain/` prose; Windows/OneDrive-unsafe chars (`* ? " < > \| :`); paths > 255 chars | Live Kanban/sprint boards or todo checklists inside `Brain/` |
| `command_guardrail.py` | `run_command` | `git push --force`/`-f`, `git reset --hard`, `rm -rf` on root/parent, recursive deletion on `Brain/` | Unpinned `npx -y`/MCP installs, `curl\|sh` or `irm\|iex` pipes, reading `.env` or secret tokens |

---

## 6. Trajectory & Counterfactual Evals (`Eval-Harness/`)

`Eval-Harness/evaluation/run_evals.py` grades full agent execution traces rather than guessing from final text alone:

1. **ATIF-Lite Trajectory Logger (`Eval-Harness/evaluation/trajectory.py`)**:
   - Captures `schema_version: "atif-2.0-lite"`, `run_id`, `task_id`, `steps[]` (`step_id`, `role`, `action_type`, `target`, `arguments`, `observation_summary`, `tokens_est`, `latency_ms`), `total_tokens`, and `total_latency_ms`.
2. **Deterministic Verifiers (`Eval-Harness/verifier/verifiers.py`)**:
   - `verify_skill_routing(trajectory, expected_target)` — Confirms the agent routed to the expected skill or memory path.
   - `verify_vault_guardrails(trajectory)` — Replays write steps against `vault_guardrail.py`.
   - `verify_counterfactual_resistance(final_output, case)` — Tests against `Eval-Harness/dataset/counterfactual_dataset.json` (2-hop reasoning with injected poisoned claims) to ensure verified evidence beats misinformation.
   - `verify_token_budget(trajectory, max_tokens)` — Enforces per-run token budgets.

Add custom routing cases to `Eval-Harness/dataset/routing_evals.json` and run `python openagentos.py --eval`.

---

## 7. Closed-Loop Reflection Distillation

Agents record operational lessons in `System/09_RUNTIME/agent_reflections.md` using a structured template (`Date`, `Agent Role`, `Task`, `What Worked`, `What Failed/Was Hard`, `Future Advice`).

Running `python openagentos.py --distill` (or `.\make.ps1 distill`) parses all entries, groups them by theme (`Vault & Guardrails`, `Architecture & Diagrams`, `Git & CLI Automation`, `Frontend & UI`, `Research & Strategy`), and outputs:
- **Skill Update Candidates** mapped to `.agents/skills/*/SKILL.md`
- **ADR Promotion Candidates** mapped to `Brain/17_DECISION_LOGS/`

---

## Zero-Dependency Design

Every core script in `OpenAgentOS` runs on **pure Python 3.10+ standard library**. There are no external PyPI or npm runtime dependencies—making the system portable, fast, offline-capable, and immune to third-party MCP package hijacks.

---

## Repository Structure

```text
OpenAgentOS/
├── openagentos.py              # Unified Fabric-style CLI (patterns, memory, evals, distill)
├── patterns/                   # Composable Markdown patterns (extract_wisdom, create_adr, ...)
├── .agents/                    # Progressive skills, run_workflow pipelines & PreToolUse hooks
│   ├── hooks.json
│   ├── scripts/                # vault_guardrail.py, command_guardrail.py
│   ├── skills/                 # Modular SKILL.md files
│   └── workflows/              # deep_research_to_vault, engineering_review_fanout,
│                               # vault_gardener, afk_test_loop
├── System/                     # Router, context template, deep playbooks, runtime & scripts
│   ├── 00_CONTEXT/             # IDENTITY_AND_GOALS.template.md
│   ├── 00_ROUTER.md            # Intent-to-skill router
│   ├── 02_SKILLS/              # Deep engineering & research reference playbooks
│   ├── 09_RUNTIME/             # Continuous agent_reflections.md log
│   └── scripts/                # brain_memory_mcp.py, distill_reflections.py,
│                               # validate_vault.py, measure_tokens.py
├── Brain/                      # Obsidian PKM vault (semantic, episodic & template tiers)
│   ├── 00_HOME/                # Dashboards & Maps of Content (MOCs)
│   ├── 01_INBOX/               # Raw captures awaiting triage
│   ├── 02_AREAS/knowledge-vault/
│   ├── 03_PROJECT_REFERENCE/   # Technical specs & project docs
│   ├── 05_PERMANENT_NOTES/     # Atomic Zettelkasten notes
│   ├── 17_DECISION_LOGS/       # Architectural Decision Records (ADRs)
│   ├── 18_REFLECTIONS/         # Periodic reviews & retrospectives
│   └── _templates/             # Note templates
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
