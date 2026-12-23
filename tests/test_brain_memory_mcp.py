import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "System" / "scripts"))

from brain_memory_mcp import BrainIndex, MCP_TOOLS, handle_tool_call  # noqa: E402


class TestBrainMemoryMCP(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.index = BrainIndex()

    def test_all_tools_have_required_boolean_annotations(self) -> None:
        required_hints = ("readOnlyHint", "destructiveHint", "idempotentHint", "openWorldHint")
        self.assertEqual(len(MCP_TOOLS), 4)
        for tool in MCP_TOOLS:
            annotations = tool.get("annotations")
            self.assertIsInstance(annotations, dict, f"{tool['name']} missing annotations")
            for hint in required_hints:
                self.assertIn(hint, annotations, f"{tool['name']} missing {hint}")
                self.assertIsInstance(annotations[hint], bool, f"{tool['name']}.{hint} must be bool")

    def test_query_memory_tool(self) -> None:
        res = handle_tool_call(self.index, "query_memory", {"query": "OpenAgentOS", "top_k": 3})
        self.assertNotIn("isError", res)
        payload = json.loads(res["content"][0]["text"])
        self.assertIsInstance(payload, list)
        self.assertGreater(len(payload), 0)
        self.assertIn("path", payload[0])

    def test_get_note_graph_tool(self) -> None:
        res = handle_tool_call(self.index, "get_note_graph", {"note_name": "README"})
        self.assertNotIn("isError", res)
        payload = json.loads(res["content"][0]["text"])
        self.assertIsInstance(payload, dict)

    def test_list_vault_health_tool(self) -> None:
        res = handle_tool_call(self.index, "list_vault_health", {"stale_days": 90})
        self.assertNotIn("isError", res)
        payload = json.loads(res["content"][0]["text"])
        self.assertIsInstance(payload, dict)

    def test_read_memory_note_tool(self) -> None:
        res = handle_tool_call(
            self.index,
            "read_memory_note",
            {"relative_path": "README.md", "max_chars": 500},
        )
        self.assertNotIn("isError", res)
        payload = json.loads(res["content"][0]["text"])
        self.assertIn("content", payload)

    def test_unknown_tool_returns_error(self) -> None:
        res = handle_tool_call(self.index, "nonexistent_tool", {})
        self.assertTrue(res.get("isError"))


if __name__ == "__main__":
    unittest.main()
