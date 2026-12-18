# OpenAgentOS Dynamic Multi-Agent Workflows (`run_workflow`)

These scripts use Antigravity's native Python `run_workflow` tool (`agent()`, `parallel()`, `phase()`, and JSON-schema-validated outputs) to orchestrate multiple specialized agents concurrently while keeping your main chat context lean.

## Available Workflows

1. **`deep_research_to_vault/workflow.py`**
   - **What it does**: Fans out 3 parallel `flash` research agents (First Principles, Systems Architecture & Failure Modes, Applied/Regional Ecosystem Verification), then runs a frontier synthesizer to cross-check citations and generate atomic Zettelkasten `[[WikiLinks]]` candidates for `Brain/`.
   - **How to trigger in chat**: *"Run the deep_research_to_vault workflow on Apache Iceberg vs BigQuery managed tables."*

2. **`engineering_review_fanout/workflow.py`**
   - **What it does**: Runs 3 read-only specialist reviewers in parallel (Correctness/Tests, Security/Auth, Data/Cost/Performance) over a target path and merges deduplicated, severity-ranked findings.
   - **How to trigger in chat**: *"Run the engineering_review_fanout workflow on `System/scripts`."*

3. **`vault_gardener/workflow.py`**
   - **What it does**: Runs 3 parallel Vault Gardener agents over `brain_memory_mcp.py` health output to triage `01_INBOX/`, suggest `[[WikiLinks]]` for orphan permanent notes, and flag stale or contradicting notes.
   - **How to trigger in chat**: *"Run the vault_gardener workflow on `Brain`."*

4. **`afk_test_loop/workflow.py`**
   - **What it does**: Enforces a Plan-and-Execute contract followed by a test-gated implementation loop (`TESTS_PASS` vs `BLOCKED`) on a target path and test command.
   - **How to trigger in chat**: *"Run the afk_test_loop workflow on `Eval-Harness` with `.\make.ps1 eval-agents`."*
