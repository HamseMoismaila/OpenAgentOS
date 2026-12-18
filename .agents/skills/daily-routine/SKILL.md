---
name: daily-routine
description: >-
  Guides daily planning, morning kickoffs ("Start my day"), deep work blocks,
  evening reflections, and weekly or monthly OpenAgentOS reviews without creating
  live task databases inside the vault.
---

# OpenAgentOS Daily Routine & Reviews

Use this skill when the user asks to start their day, generate daily priorities, plan deep work/study/build sessions, run an evening reset, or conduct a weekly/monthly review.

## Core Operating Rules

1. **No Live Task Databases in Vault**: Generate actionable priorities in chat or external trackers (Notion, GitHub Issues, calendar). Only store durable reflections, lessons learned, and permanent-note candidates inside `Brain/`.
2. **Context First**: Inspect `System/00_CONTEXT/IDENTITY_AND_GOALS.md` and recent runtime notes in `System/09_RUNTIME/` when framing priorities.

## Procedures

### 1. Morning Kickoff (`Start my day`)
1. Read `System/00_CONTEXT/IDENTITY_AND_GOALS.md` and check `Brain/01_INBOX/` for pending captures.
2. Propose **3–5 high-leverage priorities** split across:
   - **Build Focus** (engineering/projects)
   - **Learning / Research Focus** (courses, papers, IELTS, or Data/AI mastery)
   - **Review / Vault Focus** (distilling notes)
3. Suggest concrete deep-work time blocks and define what "done" looks like for each block.

### 2. Evening & Weekly Reviews
1. Summarize what was built, learned, blocked, or clarified.
2. Identify **1–3 durable insights** worthy of promotion to `Brain/05_PERMANENT_NOTES/` or a domain `NOTES.md` using `[[WikiLinks]]`.
3. Recommend the single highest-impact focus for the next session.
