# OpenAgentOS Reference Playbooks

> **Single Source of Truth:** Executable agent skills live in `.agents/skills/*/SKILL.md` (auto-discovered by Antigravity). This folder stores **deep reference playbooks** loaded on demand when a native skill needs detailed methodology. Legacy command-matrix files (`SKILL_*.md`) have been archived to `System/_ARCHIVE/02_SKILLS/`.

## Files

| File | Purpose |
| --- | --- |
| `SKILL_LIBRARY.md` | Consolidated skill map and shared skill standards |
| `CODING_SKILL.md` | High-level router directing tasks to specialized engineering playbooks |
| `FEATURE_IMPLEMENTATION_SKILL.md` | Translating approved requirements into working, tested code |
| `DEBUGGING_SKILL.md` | Finding root causes, reproducing, and fixing defects |
| `CODE_REVIEW_SKILL.md` | Evaluating code quality, structure, performance, and correctness |
| `REFACTORING_SKILL.md` | Restructuring source files safely without altering external behavior |
| `DATA_ENGINEERING_SKILL.md` | Designing database schemas, pipelines, transformations, and observability |
| `RAG_SKILL.md` | Building Retrieval-Augmented Generation retrieval and generation workflows |
| `MLOPS_SKILL.md` | Configuring local model runners (Ollama), context budgets, and metrics |
| `SYSTEM_DESIGN_SKILL.md` | Designing scalable, reliable architectures and assessing tradeoffs |
| `PROJECT_BUILDING_SKILL.md` | Deconstructing ideas/startup models into executable requirements |
| `PRODUCT_DESIGN_SKILL.md` | Scoping UX flows, navigation layouts, and low-fidelity interface wireframes |
| `PROMPT_ENGINEERING_SKILL.md` | Structuring system prompts, XML formats, and CoT model guidelines |
| `PYTHON_SKILL.md` | Writing snake_case modular code, testing scripts, and virtual environment setup |
| `RESEARCH_SKILL.md` | Gathering, evaluating, and compiling data on technical and startup topics |
| `LITERATURE_REVIEW_SKILL.md` | Surveying academic publications and compiling citation matrices |
| `LEARNING_SKILL.md` | Learning concepts through intuitive explanations, roadmaps, and practice |
| `ENGLISH_IMPROVEMENT_SKILL.md` | Practicing professional writing, speaking, and mock interviewing |

## Rule

Each skill should stay in its own Markdown file. `SKILL_LIBRARY.md` is the index and high-level map, not a replacement for detailed skill documents.
