"""Tests for the MCP server wiring (tool registration on the MCP SDK server)."""

from __future__ import annotations

import asyncio
import json
from typing import Any

from intendant.mcp_server import server

EXPECTED_TOOLS = {
    "audit_repo",
    "diff_portfolio",
    "explain_rule",
    "list_rules",
    "report_portfolio",
}


def _list_tool_names() -> set[str]:
    tools = asyncio.run(server.server.list_tools())
    return {tool.name for tool in tools}


def test_server_is_named_intendant() -> None:
    assert server.server.name == "intendant"


def test_server_registers_every_governance_tool() -> None:
    assert _list_tool_names() == EXPECTED_TOOLS


def test_list_rules_tool_round_trips_through_the_server() -> None:
    result: Any = asyncio.run(server.server.call_tool("list_rules", {"severity": "required"}))
    text = "".join(getattr(block, "text", "") for block in result.content)
    payload = json.loads(text)
    assert payload["rules"], "required rules must not be empty"
    assert all(rule["severity"] == "required" for rule in payload["rules"])


def test_server_reports_the_intendant_version() -> None:
    from intendant import __version__

    assert server.server.version == __version__
