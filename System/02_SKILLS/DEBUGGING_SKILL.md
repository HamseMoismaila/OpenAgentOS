# Debugging Skill

## Metadata

| Field    | Value        |
| -------- | ------------ |
| Name     | debugging    |
| Version  | 1.0.0        |
| Category | Engineering  |
| Tier     | Active       |

## Purpose

Enable OpenAgentOS to diagnose, isolate, and fix defects in software, systems, workflows, and reasoning processes using disciplined investigation.

## Scope Boundaries

### When To Use

- Diagnosing errors, exceptions, crashes, or incorrect behavior.
- Isolating and fixing defects in existing codebases.
- Troubleshooting infrastructure or build pipelines.
- Writing regression tests to prevent bug recurrence.

### When NOT To Use

- Implementing brand new features or functionality → use [Feature Implementation Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/FEATURE_IMPLEMENTATION_SKILL.md).
- Designing new software architectures or components → use [System Design Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/SYSTEM_DESIGN_SKILL.md).
- Code cleanups and readability enhancements with no active defect → use [Refactoring Skill](file:///c:/Users/User/OneDrive%20-%20Nilai%20University/Desktop/OpenAgentOS/System/02_SKILLS/REFACTORING_SKILL.md).

## Inputs

- Problem description and expected behavior
- Actual behavior, logs, screenshots, traces, or error messages
- Steps to reproduce
- Recent changes, environment details, and dependencies
- Relevant source code, configuration, or data

## Outputs

- Reproduction notes or minimal failing case
- Root-cause analysis with supporting evidence
- Fix or mitigation plan
- Regression tests or verification commands
- Prevention recommendations

## Workflow

1. Define the expected and actual behavior precisely.
2. Reproduce the issue or document why it cannot be reproduced.
3. Gather evidence from logs, traces, code, configuration, and inputs.
4. Form hypotheses and test them one at a time.
5. Minimize the problem to the smallest failing case.
6. Identify the root cause, not only the visible symptom.
7. Apply the smallest safe fix and verify it.
8. Add regression coverage and document lessons learned.

## Checklist

- [ ] Expected and actual behavior are documented.
- [ ] Reproduction steps are clear.
- [ ] Environment and version details are captured.
- [ ] Hypotheses are tested with evidence.
- [ ] The fix addresses the root cause.
- [ ] Regression tests or checks are added when possible.
- [ ] The final explanation distinguishes cause, fix, and prevention.

## Examples

- Diagnose a failing unit test after a dependency upgrade.
- Trace why a web request returns a 500 error.
- Find why a build works locally but fails in CI.

## Best Practices

- Do not guess when evidence can be collected.
- Change one variable at a time.
- Read error messages carefully before editing code.
- Prefer reproducible test cases over manual inspection alone.
- Keep a debugging log for complex issues.
