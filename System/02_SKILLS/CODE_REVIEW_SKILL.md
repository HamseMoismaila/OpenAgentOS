# Code Review Skill

## Metadata

| Field    | Value        |
| -------- | ------------ |
| Name     | code-review  |
| Version  | 1.0.0        |
| Category | Engineering  |
| Tier     | Draft        |

## Purpose

Enable OpenAgentOS to analyze code changes for correctness, security, performance, maintainability, and styling, providing constructive feedback and ensuring high codebase health.

## Scope Boundaries

### When To Use

- Reviewing code changes, git diffs, or pull requests.
- Auditing code files for adherence to style guides and naming conventions.
- Inspecting code changes for architectural consistency and potential bugs.
- Suggesting optimizations for performance, readability, and security.

### When NOT To Use

- Writing or implementing feature code changes → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Diagnosing or fixing active bugs → use [Debugging Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/DEBUGGING_SKILL.md).
- Cleaning up/refactoring code without altering external features → use [Refactoring Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/REFACTORING_SKILL.md).

## Inputs

- Git diff, pull request summary, or target code files
- Codebase styling guidelines and architectural standards
- Project dependencies and runtime constraints
- Acceptance criteria for the feature/change being reviewed

## Outputs

- Structured code review report
- Line-by-line feedback with inline suggestions
- Critical issues, minor warnings, and design recommendations
- Overall approval/request-for-change status

## Workflow

1. Understand the goal of the changes under review (the "why" behind the diff).
2. Read the code modifications carefully, paying attention to modified import logic and dependencies.
3. Verify logical correctness, edge cases, error handling, and resource leak risks.
4. Assess readability, modularity, naming clarity, and compliance with the project's style guide.
5. Identify security vulnerabilities (e.g., hardcoded secrets, SQL injection) and performance issues.
6. Check for regression test coverage and updated documentation.
7. Format comments constructively, categorizing issues by severity (e.g., Blockers, Enhancements, Style).

## Checklist

- [ ] Logical correctness has been verified.
- [ ] Edge cases (null values, boundary conditions, empty states) are handled.
- [ ] Error handling is robust and fails gracefully.
- [ ] No secrets, api keys, or sensitive credentials are hardcoded.
- [ ] Code complies with project style and naming conventions.
- [ ] Changes do not duplicate existing logic.
- [ ] Automated tests cover the new or modified logic.

## Examples

- Review a pull request adding database migrations.
- Audit a newly written API endpoint before deployment.
- Review a third-party library integration for compatibility.

## Best Practices

- Review the design before reviewing the details.
- Explain *why* a change is suggested, rather than just stating *what* to change.
- Praise good code and elegant implementations.
- Automate style checks (with linters) so manual reviews focus on logic and design.
