# ADR-001: OpenAgentOS Architecture

## Status
Accepted

## Context
Personal AI setups often suffer from context bloat, duplicate instructions, fragile third-party MCP dependencies, and zero regression testing on agent behavior.

## Decision
OpenAgentOS separates concerns into four clean layers:
1. **`.agents/`**: Native progressive-disclosure skills, `run_workflow` pipelines, and `PreToolUse` guardrails (`vault_guardrail.py`, `command_guardrail.py`).
2. **`System/`**: Router, identity template, deep reference playbooks, runtime reflection log, and zero-dependency stdlib scripts (`brain_memory_mcp.py`, `distill_reflections.py`).
3. **`Brain/`**: Local-first Obsidian Markdown vault organized by semantic, episodic, and procedural tiers.
4. **`Eval-Harness/`**: ATIF-lite trajectory logger and deterministic verifiers (`verify_skill_routing`, `verify_vault_guardrails`, `verify_counterfactual_resistance`).

## Related
- [[Model_Context_Protocol_MCP]]
