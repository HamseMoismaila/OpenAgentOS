# Antigravity Dynamic Workflow: Plan-and-Execute + Test-Gated AFK Loop
# Invoke via `run_workflow(ScriptPath=".../.agents/workflows/afk_test_loop/workflow.py", Args={"goal": "...", "target_path": "...", "test_command": "..."})`

goal = str(args.get("goal", "")).strip()
target_path = str(args.get("target_path", ".")).strip() or "."
test_command = str(args.get("test_command", "")).strip()

if not goal or not test_command:
    raise ValueError("Both Args['goal'] and Args['test_command'] are required.")

PLAN_SCHEMA = {
    "type": "object",
    "properties": {
        "plan_steps": {"type": "array", "items": {"type": "string"}},
        "files_to_touch": {"type": "array", "items": {"type": "string"}},
        "acceptance_criteria": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["plan_steps", "files_to_touch", "acceptance_criteria"],
}

EXEC_SCHEMA = {
    "type": "object",
    "properties": {
        "status": {"type": "string", "enum": ["TESTS_PASS", "BLOCKED"]},
        "files_modified": {"type": "array", "items": {"type": "string"}},
        "test_command_run": {"type": "string"},
        "test_output_summary": {"type": "string"},
        "reflection_note": {"type": "string"},
    },
    "required": ["status", "files_modified", "test_command_run", "test_output_summary", "reflection_note"],
}

phase("1. Plan Contract")
log(f"Creating execution contract for `{target_path}`: {goal}")

plan = await agent(
    prompt=(
        f"Inspect `{target_path}` and produce a minimal, surgical Plan-and-Execute contract for:\n"
        f"Goal: {goal}\n"
        f"Required Verification Command: `{test_command}`\n"
        "Do not edit files yet."
    ),
    schema=PLAN_SCHEMA,
    role="Execution Planner",
    model="flash",
)

phase("2. Execute & Verify Test Gate")
log(f"Executing plan and gating completion on `{test_command}`...")

result = await agent(
    prompt=(
        f"Execute the approved plan on `{target_path}` for goal: {goal}.\n\n"
        f"Plan Contract:\n{plan}\n\n"
        f"After making edits, run `{test_command}` and inspect the actual exit code and output. "
        "Iterate up to 3 attempts if tests fail. Only return status `TESTS_PASS` if the command exited 0 "
        "with all tests passing and no skipped/relaxed assertions; otherwise return `BLOCKED`."
    ),
    schema=EXEC_SCHEMA,
    role="Test-Gated Implementer",
    model="inherit",
)

return {"plan": plan, "execution": result}
