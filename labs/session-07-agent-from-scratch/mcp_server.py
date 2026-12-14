"""The same three tools, exposed through the Model Context Protocol (MCP).

In agent.py the tools live inside our own program. With MCP they live in a
separate server, and ANY MCP client (Claude, ChatGPT, Microsoft Copilot, VS Code,
Cursor, your own agent...) can discover and call them. Same functions, one
standard plug.

Uses the MCP Python SDK 2.x. Note: in SDK 1.x the class was called FastMCP
(`from mcp.server.fastmcp import FastMCP`), which is what many 2025 tutorials show.

Run (stdio transport, what desktop clients expect):
    python mcp_server.py

Inspect it in a browser with the MCP Inspector:
    npx @modelcontextprotocol/inspector python mcp_server.py
"""
from __future__ import annotations

from typing import Any

from mcp.server.mcpserver import MCPServer

import tools

server = MCPServer(
    name="acme-sales",
    instructions="Read-only weekly sales data for Acme Outdoor, a fictional retailer. Weeks run from 1 to 12.",
)


@server.tool()
def list_stores() -> list[dict[str, str]]:
    """List all Acme Outdoor stores with city and region."""
    return tools.list_stores()


@server.tool()
def sales_summary(store_id: str | None = None, start_week: int = 1, end_week: int = 12) -> dict[str, Any]:
    """Revenue, units and return rate for one store (or all stores) over a week range, by product category."""
    return tools.sales_summary(store_id, start_week, end_week)


@server.tool()
def rank_stores(metric: str = "revenue_growth", top_n: int = 6) -> list[dict[str, Any]]:
    """Rank stores from worst to best on revenue, return_rate, or revenue_growth (weeks 7-12 vs 1-6)."""
    return tools.rank_stores(metric, top_n)


if __name__ == "__main__":
    server.run()  # stdio by default
