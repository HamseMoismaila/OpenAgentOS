# System Design Skill

## Metadata

| Field    | Value         |
| -------- | ------------- |
| Name     | system-design |
| Version  | 1.0.0         |
| Category | Engineering   |
| Tier     | Active        |

## Purpose

Enable OpenAgentOS to design scalable, reliable, secure, and maintainable systems that satisfy functional and non-functional requirements.

## Scope Boundaries

### When To Use

- Designing the architecture of a new application or service.
- Evaluating data models, APIs, and integration points.
- Analyzing tradeoffs around scalability, availability, cost, and complexity.

### When NOT To Use

- Deconstructing a product idea or startup business model → use [Project Building Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/PROJECT_BUILDING_SKILL.md).
- Implementing code for features or endpoints → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Debugging pipeline or server errors → use [Debugging Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/DEBUGGING_SKILL.md).

## Inputs

- Problem statement and user workflows
- Scale estimates, traffic patterns, and data volume
- Latency, availability, consistency, and security requirements
- Existing systems, constraints, and technology preferences
- Operational requirements such as monitoring, deployment, and compliance

## Outputs

- Requirements and assumptions summary
- High-level architecture and component responsibilities
- Data model, APIs, and integration points
- Scalability, reliability, and security considerations
- Tradeoff analysis and implementation roadmap

## Workflow

1. Clarify functional requirements and key user journeys.
2. Define non-functional requirements and measurable targets.
3. Estimate scale, data volume, read/write ratios, and growth patterns.
4. Identify core entities, APIs, and data flows.
5. Propose a high-level architecture with clear component boundaries.
6. Analyze tradeoffs around consistency, availability, latency, cost, and complexity.
7. Add reliability, security, observability, and operational plans.
8. Provide phased implementation steps and failure-mode mitigations.

## Checklist

- [ ] Requirements and assumptions are stated.
- [ ] Scale estimates are reasonable and traceable.
- [ ] Component responsibilities are clear.
- [ ] Data flow and storage choices are justified.
- [ ] Failure modes and bottlenecks are considered.
- [ ] Security, privacy, and observability are included.
- [ ] Tradeoffs and alternatives are documented.

## Examples

- Design a URL shortener that supports analytics.
- Design a real-time chat system with offline delivery.
- Design a data pipeline for event ingestion and reporting.

## Best Practices

- Start simple and scale only where needed.
- Make assumptions explicit before designing around them.
- Prefer clear boundaries and well-defined interfaces.
- Design for failure, monitoring, and recovery from the beginning.
- Explain tradeoffs instead of presenting one design as perfect.
