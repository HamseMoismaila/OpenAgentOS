# Antigravity Dynamic Workflow: Automated Vault Gardener
# Invoke via `run_workflow(ScriptPath=".../.agents/workflows/vault_gardener/workflow.py", Args={"stale_days": 90})`

stale_days = int(args.get("stale_days", 90))
focus_area = str(args.get("focus_area", "all")).strip() or "all"

GARDENER_LENSES = [
    (
        "Inbox Triage Gardener",
        f"Run `python System/scripts/brain_memory_mcp.py --cli health --stale-days {stale_days}` "
        "and inspect any pending files listed under `inbox_pending` in `Brain/01_INBOX/`. "
        f"Focus area: {focus_area}. For each inbox item (if any), propose its exact target folder in `Brain/`, "
        "suggested filename, and 2-4 `[[WikiLinks]]`.",
    ),
    (
        "Orphan & Link Weaver",
        f"Run `python System/scripts/brain_memory_mcp.py --cli health --stale-days {stale_days}` "
        "to inspect `orphan_permanent_notes`. For up to 10 orphan notes in `Brain/05_PERMANENT_NOTES/`, "
        "use `brain_memory_mcp.py --cli query` to find related existing notes/MOCs and recommend specific `[[WikiLinks]]` "
        "to weave them into the graph.",
    ),
    (
        "Staleness & Contradiction Auditor",
        f"Run `python System/scripts/brain_memory_mcp.py --cli health --stale-days {stale_days}` "
        "to inspect `stale_notes_top` across semantic and episodic memory. Check `Brain/05_PERMANENT_NOTES/`, "
        "`Brain/17_DECISION_LOGS/`, and `System/09_RUNTIME/` for outdated plans, superseded decisions, "
        "or contradicting claims. Do not modify files; report concrete recommendations.",
    ),
]

LENS_SCHEMA = {
    "type": "object",
    "properties": {
        "lens": {"type": "string"},
        "recommendations": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "target_path": {"type": "string"},
                    "action": {"type": "string", "enum": ["TRIAGE", "LINK", "ARCHIVE", "UPDATE", "RESOLVE_CONFLICT"]},
                    "summary": {"type": "string"},
                    "suggested_wikilinks": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["target_path", "action", "summary", "suggested_wikilinks"],
            },
        },
        "notes": {"type": "string"},
    },
    "required": ["lens", "recommendations", "notes"],
}

phase("1. Parallel Vault Gardening Audit")
log(f"Running 3 parallel Vault Gardener lenses (stale_days={stale_days}, focus={focus_area})...")

lens_results = await parallel(
    GARDENER_LENSES,
    lambda item: agent(
        prompt=item[1],
        schema=LENS_SCHEMA,
        role=item[0],
        model="flash",
    ),
)

phase("2. Synthesizing Vault Gardener Digest")
log("Merging triage, WikiLink weaving, and staleness recommendations...")

DIGEST_SCHEMA = {
    "type": "object",
    "properties": {
        "health_summary": {"type": "string"},
        "top_actions": {"type": "array", "items": {"type": "string"}},
        "report_markdown": {"type": "string"},
    },
    "required": ["health_summary", "top_actions", "report_markdown"],
}

digest = await agent(
    prompt=(
        "Synthesize the following 3 Vault Gardener reports into a concise, actionable Markdown digest "
        "for Brain. Group by Inbox Triage, Orphan Link Weaving, and Stale/Contradiction Review. "
        "Use [[WikiLinks]] where referencing vault notes.\n\n"
        f"{lens_results}"
    ),
    schema=DIGEST_SCHEMA,
    role="Vault Gardener Synthesizer",
    model="flash",
)

return digest
