"""Standardized Agent Trajectory Schema (ATIF v2.0-inspired) for Eval-Harness."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


@dataclass
class TrajectoryStep:
    """Single execution step in an agent trajectory."""

    step_id: int
    role: str  # e.g., "router", "tool", "verifier", "assistant"
    action_type: str  # e.g., "skill_select", "tool_call", "write_file", "final_answer"
    target: str  # skill name, tool name, or file path
    arguments: dict[str, Any] = field(default_factory=dict)
    observation_summary: str = ""
    tokens_est: int = 0
    latency_ms: float = 0.0


@dataclass
class AgentTrajectory:
    """Full execution trace for an agent evaluation run."""

    schema_version: str = "atif-2.0-lite"
    run_id: str = ""
    task_id: str = ""
    agent_name: str = "OpenAgentOS"
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    steps: list[TrajectoryStep] = field(default_factory=list)
    final_output: str = ""

    @property
    def total_tokens(self) -> int:
        return sum(step.tokens_est for step in self.steps)

    @property
    def total_latency_ms(self) -> float:
        return round(sum(step.latency_ms for step in self.steps), 3)

    def add_step(
        self,
        role: str,
        action_type: str,
        target: str,
        arguments: dict[str, Any] | None = None,
        observation_summary: str = "",
        tokens_est: int = 0,
        latency_ms: float = 0.0,
    ) -> TrajectoryStep:
        step = TrajectoryStep(
            step_id=len(self.steps) + 1,
            role=role,
            action_type=action_type,
            target=target,
            arguments=arguments or {},
            observation_summary=observation_summary,
            tokens_est=tokens_est,
            latency_ms=latency_ms,
        )
        self.steps.append(step)
        return step

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        payload["total_tokens"] = self.total_tokens
        payload["total_latency_ms"] = self.total_latency_ms
        return payload


def save_trajectories(trajectories: list[AgentTrajectory], output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    data = [t.to_dict() for t in trajectories]
    output_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
