# OpenAgentOS Router
**For AI Agents:** Antigravity automatically discovers native progressive-disclosure skills under `.agents/skills/` (the sole executable skill layer). Use the table below to map user intents to native skills and optional deep reference playbooks under `System/02_SKILLS/` without loading `OpenAgentOS_COMMANDS.md` all at once.

| User Intent | Native Skill (`.agents/skills/`) | Deep Reference Playbooks (`System/02_SKILLS/`) |
|-------------|----------------------------------|---------------------------------------------------------|
| "Start my day", reviews, daily planning | `.agents/skills/daily-routine/SKILL.md` | — |
| Learning, research, studying, summaries | `.agents/skills/learning-research/SKILL.md` | `RESEARCH_SKILL.md`, `LITERATURE_REVIEW_SKILL.md`, `LEARNING_SKILL.md` |
| Building apps, writing code, PRDs, architecture | `.agents/skills/builder-projects/SKILL.md` | `SYSTEM_DESIGN_SKILL.md`, `FEATURE_IMPLEMENTATION_SKILL.md`, `DEBUGGING_SKILL.md`, `CODE_REVIEW_SKILL.md` |
| Data engineering, pipelines, dbt, warehouses | `.agents/skills/data-engineering/SKILL.md` | `DATA_ENGINEERING_SKILL.md` |
| AI agents, prompt engineering, multi-agent systems | `.agents/skills/ai-engineering/SKILL.md` | `RAG_SKILL.md`, `PROMPT_ENGINEERING_SKILL.md`, `MLOPS_SKILL.md` |
| Selecting the best AI model & thinking level per task difficulty | `~/.gemini/config/skills/model-selector/SKILL.md` (Global) | `MLOPS_SKILL.md` |
| Obsidian vault management, capture notes, links | `.agents/skills/vault-manager/SKILL.md` | — |
| IELTS Academic prep, Chris Pell, Writing/Speaking/Reading/Listening | `.agents/skills/chris/SKILL.md` | `ENGLISH_IMPROVEMENT_SKILL.md` |

For parallel multi-agent execution via `run_workflow`, see `.agents/workflows/README.md`. If a request doesn't fit these, fall back to core logic in `AGENTS.md`.
