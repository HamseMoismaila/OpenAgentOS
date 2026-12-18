---
name: builder-projects
description: >-
  Handles Builder Mode workflows including PRDs, MVP scoping, system
  architecture, implementation planning, code reviews, debugging, refactoring,
  and saving durable project specs to Brain.
---

# OpenAgentOS Builder Mode & Software Projects

Use this skill when scoping product ideas, writing PRDs, designing system architectures, planning implementations, reviewing code, refactoring, or debugging repositories.

## Builder Execution Protocol

1. **Read Context First**: Inspect relevant repository files and any existing spec in `Brain/03_PROJECT_REFERENCE/` before proposing changes.
2. **Smallest Valuable Deliverable**: Scope MVPs tightly. Define goals, non-goals, data flow, failure modes, and trade-offs before writing broad code changes (recommend `/grill-me` or `/plan` for ambiguous specs).
3. **Surgical Edits & Verification**: Make minimal, well-tested changes and run automated verification (tests, linters, typechecks, or browser verification) in the same workflow.
4. **Durable vs. Live Tracking**:
   - **Save in `Brain/`**: Architecture decisions, PRDs, post-mortems, and reusable lessons in `Brain/03_PROJECT_REFERENCE/` or `Brain/02_AREAS/knowledge-vault/<category>/PROJECTS.md` using `[[WikiLinks]]`.
   - **Keep External**: Live sprint tasks, kanban statuses, and issue queues belong in GitHub Issues, Notion, or external trackers.

## Specialized Engineering Playbooks
Load only the specific reference needed for the task at hand:
- Architecture & trade-offs: [SYSTEM_DESIGN_SKILL.md](../../../System/02_SKILLS/SYSTEM_DESIGN_SKILL.md)
- Feature delivery: [FEATURE_IMPLEMENTATION_SKILL.md](../../../System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md)
- Root-cause debugging: [DEBUGGING_SKILL.md](../../../System/02_SKILLS/DEBUGGING_SKILL.md)
- Bug/security/perf review: [CODE_REVIEW_SKILL.md](../../../System/02_SKILLS/CODE_REVIEW_SKILL.md) (or fan out via `.agents/workflows/engineering_review_fanout/workflow.py`)
- Safe restructuring: [REFACTORING_SKILL.md](../../../System/02_SKILLS/REFACTORING_SKILL.md)
