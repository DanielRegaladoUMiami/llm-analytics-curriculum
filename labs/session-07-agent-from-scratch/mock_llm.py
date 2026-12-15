"""A scripted stand-in for an LLM, so the lab runs with no API key.

It mimics the shape of an OpenAI-compatible chat completion response, and
follows a fixed plan for the "underperforming store" question:

  1. rank stores by revenue growth
  2. look at the worst store, comparing the first and second half of the quarter
  3. write an answer from the tool results

It is NOT intelligent. Its job is to let students trace every step of the
agent loop before they plug in a real model.
"""
from __future__ import annotations

import json
from types import SimpleNamespace as NS
from typing import Any


def _tool_call(call_id: str, name: str, args: dict[str, Any]) -> NS:
    return NS(id=call_id, type="function", function=NS(name=name, arguments=json.dumps(args)))


def _response(content: str | None = None, tool_calls: list[NS] | None = None) -> NS:
    message = NS(role="assistant", content=content, tool_calls=tool_calls or None)
    return NS(choices=[NS(message=message, finish_reason="tool_calls" if tool_calls else "stop")])


def _tool_results(messages: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return [json.loads(m["content"]) for m in messages if m.get("role") == "tool"]


class _Completions:
    def create(self, *, model: str, messages: list[dict[str, Any]], tools: list[dict] | None = None, **_: Any) -> NS:
        results = _tool_results(messages)
        if len(results) == 0:
            return _response(tool_calls=[_tool_call("call_1", "rank_stores", {"metric": "revenue_growth", "top_n": 3})])
        if len(results) == 1:
            worst = results[0]["result"][0]["store_id"]
            return _response(
                tool_calls=[
                    _tool_call("call_2", "sales_summary", {"store_id": worst, "start_week": 1, "end_week": 6}),
                    _tool_call("call_3", "sales_summary", {"store_id": worst, "start_week": 7, "end_week": 12}),
                ]
            )
        ranking = results[0]["result"]
        first, second = results[1]["result"], results[2]["result"]
        worst = ranking[0]
        lines = [
            f"The weakest store is {worst['store_id']}: revenue changed {worst['revenue_growth']:+.1%} "
            "from weeks 1-6 to weeks 7-12.",
            f"Revenue went from ${first['revenue']:,.0f} to ${second['revenue']:,.0f}, and the return rate "
            f"went from {first['return_rate']:.1%} to {second['return_rate']:.1%}.",
            "By category (weeks 7-12 vs 1-6):",
        ]
        before = {c["category"]: c for c in first["by_category"]}
        for cat in second["by_category"]:
            b = before[cat["category"]]
            change = cat["revenue"] / b["revenue"] - 1
            lines.append(f"- {cat['category']}: revenue {change:+.1%}, return rate {cat['return_rate']:.1%}")
        lines.append("Next step: check inventory for the category with the largest drop and product quality "
                     "for the category with rising returns.")
        return _response(content="\n".join(lines))


class MockLLM:
    """Drop-in replacement for `openai.OpenAI()` in this lab."""

    def __init__(self) -> None:
        self.chat = NS(completions=_Completions())
