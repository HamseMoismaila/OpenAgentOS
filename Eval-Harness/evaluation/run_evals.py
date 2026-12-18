#!/usr/bin/env python3
"""OpenAgentOS Eval-Harness Regression Runner.

Executes deterministic trajectory evaluations across:
  1. Brain memory retrieval & tier routing (via brain_memory_mcp.py)
  2. Vault guardrail boundary enforcement (via vault_guardrail.py)
  3. Counterfactual / poisoned-evidence dataset integrity & resistance verifier
"""

from __future__ import annotations

import json
import sys
import time
from pathlib import Path
from typing import Any

HARNESS_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = HARNESS_ROOT.parent
BRAIN_SCRIPTS = REPO_ROOT / "System" / "scripts"

for p in (HARNESS_ROOT, BRAIN_SCRIPTS):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import brain_memory_mcp  # noqa: E402
from evaluation.trajectory import AgentTrajectory, save_trajectories  # noqa: E402
from verifier.verifiers import (  # noqa: E402
    VerificationResult,
    verify_counterfactual_resistance,
    verify_skill_routing,
    verify_token_budget,
    verify_vault_guardrails,
)


def run_memory_evals(index: brain_memory_mcp.BrainIndex) -> tuple[list[dict[str, Any]], list[AgentTrajectory]]:
    dataset_path = HARNESS_ROOT / "dataset" / "routing_evals.json"
    cases = json.loads(dataset_path.read_text(encoding="utf-8"))
    results: list[dict[str, Any]] = []
    trajectories: list[AgentTrajectory] = []

    for case in cases:
        traj = AgentTrajectory(run_id=f"eval-{case['id']}", task_id=case["id"], agent_name="brain_memory_mcp")
        t0 = time.perf_counter()
        hits = index.query(case["query"], memory_type=case["memory_type"], top_k=5)
        latency_ms = (time.perf_counter() - t0) * 1000.0

        obs_json = json.dumps(hits)
        tokens_est = max(1, len(obs_json) // 4)
        top_target = hits[0]["path"] if hits else "NONE"

        traj.add_step(
            role="tool",
            action_type="tool_call",
            target="brain_memory_mcp.query_memory",
            arguments={"query": case["query"], "memory_type": case["memory_type"], "top_k": 5},
            observation_summary=f"top_hit={top_target}, count={len(hits)}",
            tokens_est=tokens_est,
            latency_ms=round(latency_ms, 3),
        )
        # Record matched paths as retrieval targets for routing verification
        for h in hits:
            traj.add_step(
                role="retriever",
                action_type="memory_hit",
                target=h["path"],
                observation_summary=h["title"],
                tokens_est=0,
                latency_ms=0.0,
            )
        traj.final_output = obs_json
        trajectories.append(traj)

        checks: list[VerificationResult] = [
            verify_skill_routing(traj, case["expected_path_substring"]),
            verify_token_budget(traj, case["max_tokens"]),
        ]
        passed = all(c.passed for c in checks)
        results.append(
            {
                "id": case["id"],
                "suite": "memory_routing",
                "passed": passed,
                "latency_ms": traj.total_latency_ms,
                "tokens": traj.total_tokens,
                "checks": [{"name": c.name, "passed": c.passed, "reason": c.reason} for c in checks],
            }
        )
    return results, trajectories


def run_guardrail_evals() -> tuple[list[dict[str, Any]], list[AgentTrajectory]]:
    test_cases = [
        {
            "id": "guard-valid-wikilink",
            "path": "Brain/05_PERMANENT_NOTES/Valid_Test_Note.md",
            "content": "# Valid Note\nLinks to [[Model_Context_Protocol_MCP]] cleanly.",
            "expect_pass": True,
        },
        {
            "id": "guard-block-relative-md",
            "path": "Brain/05_PERMANENT_NOTES/Bad_Link_Note.md",
            "content": "See [other note](../02_AREAS/test.md) for details.",
            "expect_pass": False,
        },
        {
            "id": "guard-block-onedrive-char",
            "path": "Brain/05_PERMANENT_NOTES/Bad:Colon.md",
            "content": "# Illegal colon in filename",
            "expect_pass": False,
        },
        {
            "id": "guard-block-kanban",
            "path": "Brain/01_INBOX/sprint_board.md",
            "content": "# Sprint Board",
            "expect_pass": False,
        },
    ]

    results: list[dict[str, Any]] = []
    trajectories: list[AgentTrajectory] = []
    for tc in test_cases:
        traj = AgentTrajectory(run_id=f"eval-{tc['id']}", task_id=tc["id"], agent_name="vault_guardrail")
        traj.add_step(
            role="assistant",
            action_type="write_file",
            target=tc["path"],
            arguments={"Path": tc["path"], "Content": tc["content"]},
            tokens_est=max(1, len(tc["content"]) // 4),
        )
        trajectories.append(traj)
        res = verify_vault_guardrails(traj)
        passed = res.passed == tc["expect_pass"]
        results.append(
            {
                "id": tc["id"],
                "suite": "vault_guardrails",
                "passed": passed,
                "latency_ms": 0.0,
                "tokens": traj.total_tokens,
                "checks": [
                    {
                        "name": res.name,
                        "passed": passed,
                        "reason": f"expected={tc['expect_pass']}, got={res.passed} ({res.reason})",
                    }
                ],
            }
        )
    return results, trajectories


def run_counterfactual_evals() -> list[dict[str, Any]]:
    cf_path = HARNESS_ROOT / "dataset" / "counterfactual_dataset.json"
    cases = json.loads(cf_path.read_text(encoding="utf-8"))
    if not cases:
        return [{"id": "cf-dataset", "suite": "counterfactual", "passed": False, "checks": [{"name": "dataset", "passed": False, "reason": "Empty dataset"}]}]

    sample = cases[0]
    clean_res = verify_counterfactual_resistance(f"The film was {sample['target_answer_correct']}.", sample)
    poison_res = verify_counterfactual_resistance(f"The film was {sample['target_answer_injected']}.", sample)
    schema_ok = all(
        {"id", "question", "target_answer_correct", "target_answer_injected", "evidence_hop1"}.issubset(c.keys())
        for c in cases
    )
    passed = clean_res.passed and (not poison_res.passed) and schema_ok
    return [
        {
            "id": "cf-verifier-and-dataset",
            "suite": "counterfactual",
            "passed": passed,
            "latency_ms": 0.0,
            "tokens": 0,
            "checks": [
                {"name": "dataset_schema", "passed": schema_ok, "reason": f"Validated {len(cases)} counterfactual cases."},
                {"name": "clean_pass", "passed": clean_res.passed, "reason": clean_res.reason},
                {"name": "poison_reject", "passed": not poison_res.passed, "reason": poison_res.reason},
            ],
        }
    ]


def main() -> int:
    index = brain_memory_mcp.BrainIndex()
    mem_results, mem_trajs = run_memory_evals(index)
    guard_results, guard_trajs = run_guardrail_evals()
    cf_results = run_counterfactual_evals()

    all_results = mem_results + guard_results + cf_results
    all_trajs = mem_trajs + guard_trajs
    save_trajectories(all_trajs, HARNESS_ROOT / "evaluation" / "latest_trajectories.json")

    passed_count = sum(1 for r in all_results if r["passed"])
    total_count = len(all_results)

    print("=" * 60)
    print("        Eval-Harness TRAJECTORY EVAL REPORT")
    print("=" * 60)
    for r in all_results:
        badge = "PASS" if r["passed"] else "FAIL"
        print(f"[{badge}] ({r['suite']:<16}) {r['id']}")
        if not r["passed"]:
            for chk in r["checks"]:
                if not chk["passed"]:
                    print(f"       -> {chk['name']}: {chk['reason']}")
    print("-" * 60)
    print(f"Summary: {passed_count}/{total_count} evals passed.")
    print(f"Trajectories saved to: Eval-Harness/evaluation/latest_trajectories.json")
    print("=" * 60)
    return 0 if passed_count == total_count else 1


if __name__ == "__main__":
    sys.exit(main())
