# Antigravity Dynamic Workflow: Parallel Multi-Specialist Engineering Review
# Invoke via `run_workflow(ScriptPath=".../.agents/workflows/engineering_review_fanout/workflow.py", Args={"target_path": "..."})`

target_path = args.get("target_path", ".").strip() or "."
focus_notes = args.get("focus_notes", "General engineering review").strip()

REVIEW_LENSES = [
    (
        "Correctness & Edge-Case Reviewer",
        f"Audit `{target_path}` ({focus_notes}) strictly for logic bugs, race conditions, "
        "broken error handling, and missing unit/integration tests. Cite exact file paths and line numbers.",
    ),
    (
        "Security & Boundary Reviewer",
        f"Audit `{target_path}` ({focus_notes}) strictly for credential leaks, injection vectors, "
        "missing auth/permission checks, unsafe file/path handling, and sandbox boundary risks. Cite exact file paths and lines.",
    ),
    (
        "Data, Cost & Performance Reviewer",
        f"Audit `{target_path}` ({focus_notes}) strictly for N+1 queries, unpartitioned BigQuery/SQL scans, "
        "memory leaks, non-idempotent pipeline steps, and token/API cost blowups. Cite exact file paths and lines.",
    ),
]

FINDING_SCHEMA = {
    "type": "object",
    "properties": {
        "lens": {"type": "string"},
        "findings": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "severity": {"type": "string", "enum": ["CRITICAL", "HIGH", "MEDIUM", "LOW"]},
                    "location": {"type": "string"},
                    "issue": {"type": "string"},
                    "fix": {"type": "string"},
                },
                "required": ["severity", "location", "issue", "fix"],
            },
        },
    },
    "required": ["lens", "findings"],
}

phase("1. Parallel Specialist Review")
log(f"Running {len(REVIEW_LENSES)} parallel review lenses on `{target_path}`...")

specialist_reports = await parallel(
    REVIEW_LENSES,
    lambda item: agent(
        prompt=item[1],
        schema=FINDING_SCHEMA,
        role=item[0],
        type_name="research",
        model="flash",
    ),
)

phase("2. Deduplicate & Prioritize")
SUMMARY_SCHEMA = {
    "type": "string",
}

final_report = await agent(
    prompt=(
        f"Merge and deduplicate these specialist review reports for `{target_path}`.\n\n"
        f"Reports:\n{specialist_reports}\n\n"
        "Output clean GitHub-flavored Markdown:\n"
        "1. Findings ordered CRITICAL -> HIGH -> MEDIUM -> LOW with exact file/line references and surgical fixes.\n"
        "2. Residual risks & missing test coverage summary."
    ),
    schema=SUMMARY_SCHEMA,
    role="Staff Review Aggregator",
    model="inherit",
)

print(final_report)
