---
name: ai-engineering
description: >-
  Architects AI agent harnesses, multi-agent orchestrations, RAG systems,
  prompt architectures, LLM evaluation frameworks, MLOps configurations, and
  Antigravity SDK / run_workflow pipelines.
---

# OpenAgentOS AI & Agent Engineering

Use this skill when designing single- or multi-agent systems, building RAG pipelines, writing evaluation harnesses, tuning prompts/context budgets, or scripting Antigravity `run_workflow` / Python SDK orchestrations.

## Architecture Blueprint

Separate **Prototype Design** (fast validation) from **Production Design** (scale, cost, guardrails) across 7 pillars:
1. **Mission & Model Routing**: Match model tiers to task complexity (frontier reasoning models for planning/synthesis; Flash-tier models for high-fan-out extraction and classification).
2. **Tools & Sandboxing**: Least-privilege tool schemas, deterministic validation, and idempotent side effects.
3. **Context & Memory**: Progressive disclosure (`SKILL.md`), short-term scratchpads vs. curated long-term retrieval, and explicit write rules.
4. **Orchestration**: Prefer deterministic code (`run_workflow` with `parallel()` / `pipeline()`) when fan-out structure is known; use autonomous subagents when exploration is open-ended.
5. **RAG Pipeline**: Chunking strategy, hybrid retrieval (lexical + dense + reranking), provenance citations, and index freshness.
6. **Evaluation Harness**: Golden datasets, deterministic assertions, LLM-as-judge rubrics, and latency/token-cost tracking.
7. **Safety & Failure Handling**: Retries, schema enforcement, prompt-injection boundaries, and human-in-the-loop gates.

## Reusable References & Workflows
- RAG architecture playbook: [RAG_SKILL.md](../../../System/02_SKILLS/RAG_SKILL.md)
- Local runners & context budgets: [MLOPS_SKILL.md](../../../System/02_SKILLS/MLOPS_SKILL.md)
- Prompt structuring: [PROMPT_ENGINEERING_SKILL.md](../../../System/02_SKILLS/PROMPT_ENGINEERING_SKILL.md)
- Multi-agent workflow scripts: `.agents/workflows/`
