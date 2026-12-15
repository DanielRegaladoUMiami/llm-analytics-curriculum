[← Session 7](../../sessions/07-tool-calling-agent-loop-mcp/README.md) · [Overview](../../README.md)

# Session 7 lab · An AI agent from scratch, then MCP

The [session 7](../../sessions/07-tool-calling-agent-loop-mcp/README.md) hands-on · [open the notebook in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/labs/session-07-agent-from-scratch/lab.ipynb). Students build an agent **without a framework**, so that in session 8 they can see exactly what a framework (harness) adds.

**Case:** *Acme Outdoor*, a fictional retailer with 6 stores, 4 product categories and 12 weeks of synthetic sales. A manager asks: *"Which store is underperforming this quarter, and what is driving it?"* One store was built to decline in the second half, so the agent has something real to find.

## What is inside

| File | What it shows |
|---|---|
| [`lab.ipynb`](lab.ipynb) | The guided walkthrough, with exercises. Start here |
| [`tools.py`](tools.py) | Three analysis functions, their JSON schemas, and a safe dispatcher that returns errors to the model instead of crashing |
| [`agent.py`](agent.py) | The agent loop in plain Python: reason → act → observe, with a step limit |
| [`mock_llm.py`](mock_llm.py) | A scripted stand-in for an LLM, so everything runs **offline with no API key** |
| [`mcp_server.py`](mcp_server.py) | The same tools exposed through the **Model Context Protocol** |
| [`data/`](data/make_data.py) | The synthetic dataset and the [script that generates it](data/make_data.py) (seeded) |
| [`tests/`](tests/test_lab.py) | Six tests: data, tools, error handling, the loop, the step limit and the MCP server |

## Quick start

```bash
pip install -r requirements.txt

python agent.py --mock     # offline: the scripted model walks through the loop
pytest -q                  # 6 tests
jupyter lab lab.ipynb      # the guided version
```

Example offline run:

```
  step 1: rank_stores({"metric": "revenue_growth", "top_n": 3}) -> ok
  step 2: sales_summary({"store_id": "S04", "start_week": 1, "end_week": 6}) -> ok
  step 2: sales_summary({"store_id": "S04", "start_week": 7, "end_week": 12}) -> ok

Answer (3 steps, stopped by answer):
The weakest store is S04: revenue changed -31.3% from weeks 1-6 to weeks 7-12.
...
- Camping: revenue -48.9%, return rate 5.0%
- Footwear: revenue -17.2%, return rate 17.0%
```

## Using a real model

The agent talks to any **OpenAI-compatible** endpoint, so the same code works with the course's hosted provider or a free local model. In the notebook, set `USE_MOCK = False` and pick an option in the same cell. From the command line, set:

| Provider | `LLM_BASE_URL` | `LLM_API_KEY` | `LLM_MODEL` |
|---|---|---|---|
| OpenAI | *(leave unset)* | your OpenAI key | a model that supports tool calling |
| [Ollama](https://docs.ollama.com/API/openai-compatibility) (local, free) | `http://localhost:11434/v1` | `ollama` | a local model that supports tool calling |

```bash
export LLM_BASE_URL=http://localhost:11434/v1 LLM_API_KEY=ollama LLM_MODEL=<your-model>
python agent.py "Which store is underperforming, and why?"
```

## MCP

```bash
python mcp_server.py                                              # stdio server for desktop clients
npx @modelcontextprotocol/inspector python mcp_server.py          # inspect it in the browser
```

> **Teaching note:** this lab uses the **MCP Python SDK 2.x**, where the server class is `MCPServer` (`from mcp.server.mcpserver import MCPServer`). Many 2025 tutorials, including several short courses, use the 1.x name `FastMCP`. Tell students so they are not confused.

## Exercises (in the notebook)

1. Run a real model 5 times. Are the tool calls the same each time?
2. Add a `weekly_trend` tool to both `tools.py` and `mcp_server.py`. Which one needed a hand-written schema?
3. Measure **tool-selection accuracy** on the small test set, then extend it to 10 questions.
4. **Project:** swap in your team's own tabular data and tools, and keep the loop unchanged.

## Where this leads

- **Session 8 (harness):** port this loop to LangGraph and add tracing, state, permissions, retries and a step budget. Compare the code side by side.
- **Session 9 (workflows):** the same loop becomes one of three designs (workflow, agent, evaluator-optimizer loop) for customer support messages, compared on accuracy, cost and human interventions.
- **Session 11 (evaluation):** this agent's trajectories are scored with test cases: the right tools, the right answer, and the number of steps.
