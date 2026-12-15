"""Tests for the session 7 lab. Run from the lab folder:  pytest -q"""
import asyncio
import json
import sys
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import tools  # noqa: E402
from agent import run_agent  # noqa: E402
from mock_llm import MockLLM  # noqa: E402


def test_data_shape():
    df = tools.load_sales()
    assert len(df) == 6 * 12 * 4
    assert set(df.columns) >= {"store_id", "week", "category", "units", "revenue", "returns"}


def test_worst_store_is_the_planted_one():
    ranking = tools.rank_stores("revenue_growth", top_n=1)
    assert ranking[0]["store_id"] == "S04"
    assert ranking[0]["revenue_growth"] < 0


def test_tool_errors_are_returned_not_raised():
    out = tools.execute_tool("sales_summary", json.dumps({"store_id": "S99"}))
    assert "error" in out
    out = tools.execute_tool("drop_table", "{}")
    assert "error" in out


def test_agent_loop_with_mock_model():
    result = run_agent("Which store is underperforming?", MockLLM(), "mock", verbose=False)
    assert result.stopped_by == "answer"
    assert "S04" in result.answer
    tool_calls = [t for t in result.trace if t["type"] == "tool"]
    assert [t["name"] for t in tool_calls] == ["rank_stores", "sales_summary", "sales_summary"]
    assert all(t["ok"] for t in tool_calls)


def test_step_limit_stops_the_loop():
    result = run_agent("Which store is underperforming?", MockLLM(), "mock", max_steps=1, verbose=False)
    assert result.stopped_by == "max_steps"


def test_mcp_server_exposes_the_same_tools():
    import mcp_server

    listed = asyncio.run(mcp_server.server.list_tools())
    assert {t.name for t in listed} == set(tools.TOOLS)
