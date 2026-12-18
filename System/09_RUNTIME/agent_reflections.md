# Agent Reflections

This file is a continuous log of operational lessons learned by OpenAgentOS agents.
Run `.\make.ps1 distill` (or `make distill`) to extract recurring themes into Skill & ADR promotion candidates.

## Template
**Date:** YYYY-MM-DD
**Agent Role:** [Who did the work]
**Task:** [Short description]
**What Worked:** [1-2 sentences]
**What Failed/Was Hard:** [1-2 sentences]
**Future Advice:** [Actionable rule for future runs]

---

## The Log

**Date:** 2026-12-19
**Agent Role:** Systems Architect
**Task:** Bootstrapped OpenAgentOS with PreToolUse guardrails and local memory MCP
**What Worked:** Separating executable skills (`.agents/skills/`) from deep reference playbooks (`System/02_SKILLS/`) eliminated context drift and lowered instruction tokens.
**What Failed/Was Hard:** Unpinned third-party MCP servers introduce supply-chain risk.
**Future Advice:** Keep core memory and guardrail tooling in zero-dependency stdlib Python and enforce `PreToolUse` checks on `run_command` and vault writes.
