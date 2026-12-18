# Eval-Harness

Evaluation-Driven Development (EDD) suite for OpenAgentOS agents, memory retrieval, guardrails, and counterfactual reasoning.

## Structure
- `evaluation/trajectory.py` — ATIF v2.0-lite trajectory schema (`AgentTrajectory`, `TrajectoryStep`) and JSON exporter.
- `verifier/verifiers.py` — Deterministic verifiers (`verify_skill_routing`, `verify_vault_guardrails`, `verify_counterfactual_resistance`, `verify_token_budget`).
- `evaluation/run_evals.py` — Regression runner executing memory routing, guardrail boundary, and counterfactual dataset checks.
- `dataset/OpenAgentOS_routing_evals.json` — Golden retrieval & routing cases for `brain_memory_mcp.py`.
- `dataset/counterfactual_dataset.json` — 2-hop counterfactual / poisoned-evidence benchmark dataset.

## Run
```powershell
.\make.ps1 eval-agents
# or directly:
python Eval-Harness/evaluation/run_evals.py
```
