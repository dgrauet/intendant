"""MCP server exposing intendant governance tools over stdio.

Run via ``intendant mcp`` (see :mod:`intendant.commands.mcp`). Requires the
optional ``mcp`` extra (MCP Python SDK 2.x): ``uv tool install 'intendant[mcp]'``.
"""

from __future__ import annotations

from typing import Any

from mcp.server.mcpserver import MCPServer

from intendant import __version__
from intendant.mcp_server import handlers

server = MCPServer("intendant", version=__version__)


@server.tool()
def audit_repo(
    path: str, severity: str | None = None, enable: list[str] | None = None
) -> dict[str, Any]:
    """Audit a single repo against its `.intendant.toml` configuration.

    Args:
        path: Absolute path to the repo root.
        severity: Optional filter — "required", "recommended", or "optional".
        enable: Optional IDs of opt-in rules to run as well (see `list_rules`).
    """
    return handlers.audit_repo(path, severity=severity, enable=enable)


@server.tool()
def explain_rule(rule_id: str) -> dict[str, Any]:
    """Return the handbook entry for a rule (e.g., "RL002", "PYTHON_LO001")."""
    return handlers.explain_rule(rule_id)


@server.tool()
def list_rules(stack: str | None = None, severity: str | None = None) -> dict[str, Any]:
    """List registered governance rules, optionally filtered by stack and severity."""
    return handlers.list_rules(stack=stack, severity=severity)


@server.tool()
def report_portfolio(
    path: str, maxdepth: int = 2, enable: list[str] | None = None
) -> dict[str, Any]:
    """Scan a directory for governed repos and return a per-repo portfolio report.

    `enable` optionally lists opt-in rules to run on every repo (see `list_rules`).
    """
    return handlers.report_portfolio(path, maxdepth=maxdepth, enable=enable)


@server.tool()
def diff_portfolio(path: str, against: str | None = None, maxdepth: int = 2) -> dict[str, Any]:
    """Diff the current portfolio scan against a snapshot (latest by default)."""
    return handlers.diff_portfolio(path, against=against, maxdepth=maxdepth)


def run() -> None:
    """Launch the MCP server over stdio."""
    server.run()


if __name__ == "__main__":
    run()
