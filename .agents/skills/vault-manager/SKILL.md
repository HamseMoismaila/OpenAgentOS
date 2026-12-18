---
name: vault-manager
description: Manage, validate, organize, and audit the OpenAgentOS Obsidian knowledge vault and token budget.
---

# OpenAgentOS Vault & Token Manager

Use this skill when the user asks to organize their inbox, validate vault integrity, audit token consumption, or clean notes.

## Commands & Workflows

### 1. Token Budget & System Audit
To inspect current token usage against target budgets:
```powershell
python System/scripts/measure_tokens.py
```

### 2. Vault Structure & Integrity Validation
To verify all category directories have their required standard files (`README.md`, `NOTES.md`, `RESOURCES.md`, `PROJECTS.md`, `IDEAS.md`):
```powershell
python System/scripts/validate_vault.py
```

### 3. Automated Inbox Organization (Gemini-powered)
To triage raw notes from `Brain/01_INBOX/` into their appropriate domain category:
```powershell
python System/scripts/organize_vault.py
```

## Note Standards & Placement Rules
Before editing any domain category, inspect its local `README.md` or `NOTES.md` first. Use `[[WikiLinks]]` for all internal vault connections and keep paths OneDrive-safe.

* **Temporary Captures**: `Brain/01_INBOX/` (capture first, organize second)
* **Permanent / Atomic Zettelkasten Notes**: `Brain/05_PERMANENT_NOTES/` (one durable idea per note, written in your own words)
* **Project Specifications**: `Brain/03_PROJECT_REFERENCE/`
* **Domain Categories**: `Brain/02_AREAS/knowledge-vault/<category>/`
  * `README.md` — Scope, workflow, quality standards
  * `NOTES.md` — Short notes, definitions, summaries, study logs
  * `RESOURCES.md` — Trusted links, books, papers, courses, datasets (with why they matter)
  * `PROJECTS.md` — Experiments, assignments, prototypes, deliverables
  * `IDEAS.md` — Raw ideas, research questions, product concepts

