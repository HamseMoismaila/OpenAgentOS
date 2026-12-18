# Antigravity Dynamic Workflow: Deep Research -> Verified Vault Synthesis
# Invoke via `run_workflow(ScriptPath=".../.agents/workflows/deep_research_to_vault/workflow.py", Args={"topic": "..."})`

topic = args.get("topic", "").strip()
target_category = args.get("target_category", "auto-detect").strip()

if not topic:
    raise ValueError("Args['topic'] is required.")

ANGLES = [
    (
        "First Principles & Primary Sources",
        f"Research '{topic}' from first principles and authoritative primary sources. "
        "Extract core mechanisms, definitions, and seminal references with URLs. "
        "Separate verified facts from interpretations.",
    ),
    (
        "Systems Architecture & Failure Modes",
        f"Analyze '{topic}' like a Staff Systems/Data/AI Architect. "
        "Detail production trade-offs, cost/latency bottlenecks, failure modes, and anti-patterns.",
    ),
    (
        "Applied Ecosystem & Verification Check",
        f"Investigate real-world industry adoption, benchmarks, or regional/startup implications for '{topic}'. "
        "Verify fast-changing market, funding, or regulatory claims via live search; never invent citations "
        "(especially Quranic or East Africa startup data—mark any unverified claim explicitly).",
    ),
]

ANGLE_SCHEMA = {
    "type": "object",
    "properties": {
        "angle": {"type": "string"},
        "verified_facts": {"type": "array", "items": {"type": "string"}},
        "tradeoffs_or_nuances": {"type": "array", "items": {"type": "string"}},
        "open_questions": {"type": "array", "items": {"type": "string"}},
        "sources": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["angle", "verified_facts", "tradeoffs_or_nuances", "open_questions", "sources"],
}

phase("1. Parallel Multi-Angle Research")
log(f"Dispatching {len(ANGLES)} parallel Flash research agents for: {topic}")

angle_findings = await parallel(
    ANGLES,
    lambda item: agent(
        prompt=item[1],
        schema=ANGLE_SCHEMA,
        role=f"Researcher: {item[0]}",
        model="flash",
    ),
)

phase("2. Factual Integrity & Synthesis")
log("Cross-checking claims and drafting Obsidian [[WikiLinks]] vault candidates...")

SYNTHESIS_SCHEMA = {
    "type": "object",
    "properties": {
        "executive_brief_markdown": {"type": "string"},
        "contradictions_or_unverified": {"type": "array", "items": {"type": "string"}},
        "recommended_vault_path": {"type": "string"},
        "permanent_note_candidates": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "title": {"type": "string"},
                    "atomic_idea": {"type": "string"},
                    "suggested_wikilinks": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["title", "atomic_idea", "suggested_wikilinks"],
            },
        },
    },
    "required": [
        "executive_brief_markdown",
        "contradictions_or_unverified",
        "recommended_vault_path",
        "permanent_note_candidates",
    ],
}

synthesis = await agent(
    prompt=(
        f"Synthesize these 3 independent research findings on '{topic}' (target vault category: {target_category}).\n\n"
        f"Findings JSON:\n{angle_findings}\n\n"
        "Rules:\n"
        "1. Cross-check contradictions and quarantine anything unverified.\n"
        "2. Write concisely in your clear architectural style.\n"
        "3. Use Obsidian [[WikiLinks]] for internal concept connections (no relative .md links).\n"
        "4. Propose 2-3 atomic Zettelkasten permanent-note candidates for `Brain/05_PERMANENT_NOTES/`."
    ),
    schema=SYNTHESIS_SCHEMA,
    role="Lead Research Synthesizer",
    model="inherit",
)

print(synthesis["executive_brief_markdown"])
log(f"Recommended Vault Path: {synthesis['recommended_vault_path']}")
log(f"Permanent Note Candidates: {len(synthesis['permanent_note_candidates'])}")
for cand in synthesis["permanent_note_candidates"]:
    links = ", ".join(cand["suggested_wikilinks"])
    log(f"  - {cand['title']}: {cand['atomic_idea']} ({links})")
