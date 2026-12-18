# Model Context Protocol (MCP)

The **Model Context Protocol (MCP)** standardizes how AI agents discover and interact with local filesystems, databases, and external APIs over JSON-RPC 2.0.

## Why It Matters in OpenAgentOS
- Replaces brittle custom prompt glue with a uniform tool interface (`tools/list`, `tools/call`).
- Enables read-mostly local memory queries (`query_memory`, `get_note_graph`, `list_vault_health`) via `System/scripts/brain_memory_mcp.py`.
- Security must be enforced at the tool boundary (pinned dependencies, path-traversal guards, and `PreToolUse` command hooks).

## Related Notes
- [[ADR_001_OpenAgentOS_Architecture]]
