# Prompt Engineering Skill

## Metadata

| Field    | Value              |
| -------- | ------------------ |
| Name     | prompt-engineering |
| Version  | 1.0.0              |
| Category | Engineering        |
| Tier     | Draft              |

## Purpose

Enable OpenAgentOS to design robust, deterministic, and highly structured prompts, system instructions, and agent templates to control LLM outputs, formatting, and behavioral constraints.

## Scope Boundaries

### When To Use

- Crafting system prompts, agent instructions, and behavioral templates.
- Enforcing output constraints (e.g., schemas, XML containment, markdown structures).
- Implementing few-shot examples or chain-of-thought instructions inside prompts.
- Designing routing prompts to direct traffic between multiple models.

### When NOT To Use

- operating hosting endpoints, fine-tuning scripts, or embeddings → use [MLOps Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/MLOPS_SKILL.md).
- Implementing client code or backend scripts connecting to model APIs → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Crafting vector indices or data chunking mechanisms → use [RAG Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/RAG_SKILL.md).

## Inputs

- LLM platform specifications (e.g., system instructions capability, max output tokens, model version)
- Expected task context and user inputs
- Output constraints (e.g., JSON schema, XML tags, tone guides)
- Failsafe patterns (how the model should respond when failing)

## Outputs

- Configured system instructions, system messages, or user prompt templates
- Markdown/XML schema definition block for inputs and outputs
- Few-shot execution examples
- Evaluation criteria for validation

## Workflow

1. State the prompt objective and identify the target LLM capabilities and constraints.
2. Outline system roles, constraints, formatting rules, and guidelines.
3. Use XML tags (e.g., `<context>`, `<rules>`, `<output_format>`) to structure information cleanly.
4. Integrate few-shot examples (input/output pairs) to establish style and format patterns.
5. Apply Chain-of-Thought (CoT) prompts for reasoning-heavy tasks.
6. Review prompts against typical failure modes (verbosity, safety refusal, instruction-following slips).
7. Test prompt execution across multiple runs to verify consistency.

## Checklist

- [ ] System role and task instructions are clear.
- [ ] Output formatting is explicitly specified (e.g., "Respond ONLY with a valid JSON block").
- [ ] XML delimiters are used to wrap dynamic user inputs.
- [ ] Few-shot examples are syntactically correct and match constraints.
- [ ] Model constraints are defined (e.g., "Do not apologize," "Keep answers under 3 sentences").

## Examples

- Construct system prompt instructions for a Somali-English translator agent.
- Design XML schemas for a structured task-extraction assistant prompt.
- Create system instructions for a career-coach agent inside AI Career OS.

## Best Practices

- Use clear headers, capitalization, and markdown formatting to separate instruction sections.
- Anchor instructions: place the most critical constraints at the very end of the prompt (recency effect).
- Avoid double negatives in instructions; tell the model what *to* do instead of what *not* to do when possible.
- Provide a structured escape route: instruct the model on what to return if the input query is invalid or context is missing.
