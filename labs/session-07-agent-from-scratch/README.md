[← Session 7](../../sessions/07-tool-calling-agent-loop-mcp/README.md) · [Overview](../../README.md)

# Sample lab · An AI agent from scratch, then MCP

A runnable version of the [session 7](../../sessions/07-tool-calling-agent-loop-mcp/README.md) hands-on. Students build an agent **without a framework**, so that in session 8 they can see exactly what a framework (harness) adds.

**Case:** *Acme Outdoor*, a fictional retailer with 6 stores, 4 product categories and 12 weeks of synthetic sales. A manager asks: *"Which store is underperforming this quarter, and what is driving it?"* One store was built to decline in the second half, so the agent has something real to find.

## What is inside

| File | What it shows |
|---|---|
| [`lab.ipynb`](lab.ipynb) | The guided walkthrough, with exercises. Start here |
| [`tools.py`](tools.py) | Three analysis functions, their JSON schemas, and a safe dispatcher that returns errors to the model instead of crashing |
| [`agent.py`](agent.py) | The agent loop in plain Python: reason → act → observe, with a step limit |
| [`mock_llm.py`](mock_llm.py) | A scripted stand-in for an LLM, so everything runs **offline with no API key** |
| [`mcp_server.py`](mcp_server.py) | The same tools exposed through the **Model Context Protocol** |
| [`data/`](data/) | The synthetic dataset and the script that generates it (seeded) |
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

The agent talks to any **OpenAI-compatible** endpoint, so the same code works with a hosted provider, a local model or open models on Hugging Face. Set:

| Provider | `LLM_BASE_URL` | `LLM_API_KEY` | `LLM_MODEL` |
|---|---|---|---|
| OpenAI | *(leave unset)* | your OpenAI key | a model that supports tool calling |
| [Ollama](https://docs.ollama.com/API/openai-compatibility) (local, free) | `http://localhost:11434/v1` | `ollama` | a local model that supports tool calling |
| [Hugging Face router](https://huggingface.co/docs/inference-providers/index) | `https://router.huggingface.co/v1` | your HF token | an open model listed by Inference Providers. **Not free:** free accounts have no Inference Providers credits ([pricing](https://huggingface.co/docs/inference-providers/pricing)) |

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

- **Session 8 (harness):** port this loop to LangGraph and add state, permissions, retries and tracing. Compare the code side by side.
- **Session 9 (workflows):** solve the same question as a fixed pipeline, as this agent, and as an evaluator-optimizer loop, then compare accuracy, cost and latency.
