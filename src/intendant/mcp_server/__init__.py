"""Intendant MCP server — expose audit/explain/report tools to MCP clients.

The handler functions in :mod:`intendant.mcp_server.handlers` are plain Python
that returns JSON-serializable dicts. The :mod:`intendant.mcp_server.server`
module wraps them as MCP server tools for stdio transport.
"""
