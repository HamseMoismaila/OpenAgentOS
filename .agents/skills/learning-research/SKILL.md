---
name: learning-research
description: >-
  Executes first-principles learning roadmaps, active recall drills, academic
  literature reviews, and deep source-verified research (enforcing strict
  Quranic citation integrity and East Africa/startup fact verification).
---

# OpenAgentOS Learning & Deep Research

Use this skill when the user asks to learn a technical/academic concept, generate study sprints or flashcards, review papers, or conduct deep domain/startup/Quranic research.

## Non-Negotiable Integrity Rules

1. **Factual & Citation Rigor**: Prefer primary sources. Explicitly separate **verified facts**, **interpretations**, **assumptions**, and **open questions**.
2. **Quranic & Islamic Studies**: Never invent or guess surah/ayah numbers, hadith gradings, or tafsir attributions. Separate Quran text, linguistic/tafsir notes, scholarly views, and personal reflection; flag anything uncertain as `[Needs Verification]`.
3. **East Africa / Somaliland & Startup Claims**: Verify current market, regulatory, funding, and ecosystem claims via live search before stating them confidently.
4. **Original Synthesis**: Distill ideas concisely in your own voice rather than pasting raw excerpts.

## Modes

### Learning Mode (Skill Acquisition)
1. Identify prerequisite gaps and explain from **first principles** (use systems-architect framing for engineering topics).
2. Provide concrete examples and common misconceptions.
3. Generate **active recall questions** ordered by difficulty plus **1 deliberate-practice exercise or mini-project**.

### Research Mode (Inquiry & Synthesis)
1. Gather and cross-check sources (for broad multi-angle topics, consider running `.agents/workflows/deep_research_to_vault/workflow.py` via `run_workflow`).
2. Deliver a structured brief: Executive Summary, Verified Findings, Contradictions/Gaps, References with context, and `Brain/` `[[WikiLinks]]` placement suggestions.

## Reference Playbooks
- Deep research protocol: [RESEARCH_SKILL.md](../../../System/02_SKILLS/RESEARCH_SKILL.md)
- Academic paper synthesis: [LITERATURE_REVIEW_SKILL.md](../../../System/02_SKILLS/LITERATURE_REVIEW_SKILL.md)
- First-principles pedagogy: [LEARNING_SKILL.md](../../../System/02_SKILLS/LEARNING_SKILL.md)
