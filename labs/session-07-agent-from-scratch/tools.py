"""Tools the agent can call.

Each tool is a plain, tested Python function over the sales data. The model
never touches the data directly: it can only ask for one of these functions,
with arguments, and read the result. That is the core idea of tool calling.

TOOL_SCHEMAS describes the tools to the model (name, purpose, arguments) in the
JSON Schema format used by OpenAI-compatible APIs.
"""
from __future__ import annotations

import json
from functools import lru_cache
from pathlib import Path
from typing import Any

import pandas as pd

DATA_PATH = Path(__file__).parent / "data" / "acme_sales.csv"
FIRST_WEEK, LAST_WEEK = 1, 12


@lru_cache(maxsize=1)
def load_sales() -> pd.DataFrame:
    return pd.read_csv(DATA_PATH)


def _check_weeks(start_week: int, end_week: int) -> None:
    if not (FIRST_WEEK <= start_week <= end_week <= LAST_WEEK):
        raise ValueError(f"weeks must satisfy {FIRST_WEEK} <= start_week <= end_week <= {LAST_WEEK}")


# ---------------------------------------------------------------- tools


def list_stores() -> list[dict[str, str]]:
    """Return every store with its city and region."""
    df = load_sales()[["store_id", "city", "region"]].drop_duplicates()
    return df.sort_values("store_id").to_dict(orient="records")


def sales_summary(store_id: str | None = None, start_week: int = FIRST_WEEK, end_week: int = LAST_WEEK) -> dict[str, Any]:
    """Revenue, units and return rate for one store (or all stores), by category."""
    _check_weeks(start_week, end_week)
    df = load_sales()
    df = df[(df.week >= start_week) & (df.week <= end_week)]
    if store_id is not None:
        if store_id not in set(df.store_id):
            raise ValueError(f"unknown store_id {store_id!r}; call list_stores first")
        df = df[df.store_id == store_id]
    by_cat = df.groupby("category").agg(units=("units", "sum"), revenue=("revenue", "sum"), returns=("returns", "sum"))
    by_cat["return_rate"] = (by_cat.returns / by_cat.units).round(3)
    return {
        "store_id": store_id or "ALL",
        "weeks": [start_week, end_week],
        "revenue": round(float(df.revenue.sum()), 2),
        "units": int(df.units.sum()),
        "return_rate": round(float(df.returns.sum() / df.units.sum()), 3),
        "by_category": by_cat.round(2).reset_index().to_dict(orient="records"),
    }


def rank_stores(metric: str = "revenue_growth", top_n: int = 6) -> list[dict[str, Any]]:
    """Rank stores by revenue, return_rate, or revenue_growth (weeks 7-12 vs 1-6)."""
    df = load_sales()
    g = df.groupby("store_id")
    table = pd.DataFrame(
        {
            "revenue": g.revenue.sum(),
            "return_rate": g.returns.sum() / g.units.sum(),
            "revenue_growth": df[df.week >= 7].groupby("store_id").revenue.sum()
            / df[df.week <= 6].groupby("store_id").revenue.sum()
            - 1,
        }
    )
    if metric not in table.columns:
        raise ValueError(f"metric must be one of {list(table.columns)}")
    ascending = metric != "return_rate"  # worst first: lowest revenue/growth, highest returns
    out = table.sort_values(metric, ascending=ascending).head(top_n).round(3)
    return out.reset_index().to_dict(orient="records")


# ------------------------------------------------------- registry + schemas

TOOLS = {"list_stores": list_stores, "sales_summary": sales_summary, "rank_stores": rank_stores}

TOOL_SCHEMAS = [
    {
        "type": "function",
        "function": {
            "name": "list_stores",
            "description": "List all Acme Outdoor stores with city and region.",
            "parameters": {"type": "object", "properties": {}, "additionalProperties": False},
        },
    },
    {
        "type": "function",
        "function": {
            "name": "sales_summary",
            "description": "Revenue, units and return rate for one store or all stores over a week range, broken down by product category.",
            "parameters": {
                "type": "object",
                "properties": {
                    "store_id": {"type": "string", "description": "Store id such as 'S01'. Omit for all stores."},
                    "start_week": {"type": "integer", "minimum": 1, "maximum": 12},
                    "end_week": {"type": "integer", "minimum": 1, "maximum": 12},
                },
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "rank_stores",
            "description": "Rank stores from worst to best on a metric. revenue_growth compares weeks 7-12 with weeks 1-6.",
            "parameters": {
                "type": "object",
                "properties": {
                    "metric": {"type": "string", "enum": ["revenue", "return_rate", "revenue_growth"]},
                    "top_n": {"type": "integer", "minimum": 1, "maximum": 6},
                },
                "required": ["metric"],
                "additionalProperties": False,
            },
        },
    },
]


def execute_tool(name: str, arguments_json: str) -> dict[str, Any]:
    """Run a tool requested by the model. Errors go back to the model as data, so it can recover."""
    if name not in TOOLS:
        return {"error": f"unknown tool {name!r}"}
    try:
        args = json.loads(arguments_json or "{}")
        return {"result": TOOLS[name](**args)}
    except Exception as exc:  # noqa: BLE001 - every failure is reported to the model
        return {"error": f"{type(exc).__name__}: {exc}"}
