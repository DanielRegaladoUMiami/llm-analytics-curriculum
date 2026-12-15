# Session 7 · Tool calling, the agent loop and MCP

*Module 3 · Agent Engineering: engineer the system* · 2 hours

[← Session 6](../06-retrieval-augmented-generation/README.md) · [Overview](../../README.md) · [Session 8 →](../08-agent-harness-engineering/README.md)

---

> **By the end of this session, students can** explain how an LLM "uses tools", read a 60-line agent written in plain Python, connect the agent to a company's data safely, and explain what MCP standardizes.

## Why this session comes here
Everything so far (structured outputs, context, retrieval) can become a **tool**. Students discover they already have the building blocks of an agent. Following [CS329Z](https://cs329z.stanford.edu/), the agent is shown **in plain Python before any framework**, so session 8 can show what a framework adds.

## Key topics

**From answering to acting**
- What a tool is: a function, an API, a SQL query, a calculator, a search.
- Why LLMs should not do math or look up numbers "in their head": the tool does it, the model decides when.

**Function calling**
- Describing a tool to the model: name, purpose and typed arguments (a schema, like session 3).
- The model chooses a tool and its arguments; **your code** runs it. The model never touches the data directly.
- Writing good tool descriptions is prompt engineering for tools.

**The agent loop**
- Reason → act → observe, repeated until done.
- Stop conditions and a maximum number of steps (an agent must never loop forever).
- Errors returned to the model as information, so it can recover.

**Safe tool design for business data**
- Read-only tools first; write actions (send, update, pay) need approval.
- Validating arguments and limiting what a tool can return.
- Tools for analytics: SQL and text-to-SQL, pandas summaries, KPI calculators, internal APIs.

**MCP (Model Context Protocol)**
- The problem it solves: every app × every data source = too many custom connections.
- The pieces: host app, client, server; what a server exposes (tools, resources, prompts); local vs. remote servers.
- The ecosystem: the same server works in Claude, ChatGPT, Microsoft Copilot, VS Code and custom agents. MCP is now vendor-neutral under the Linux Foundation's [Agentic AI Foundation](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/).
- Security: only connect servers you trust, and give them the least access possible.

**Agent vs. chatbot vs. workflow** (preview of session 9)

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:45 | Concepts: tools and the loop |
| 0:45 to 1:05 | Concepts: MCP |
| 1:05 to 1:50 | Hands-on: the [sample lab](../../labs/session-07-agent-from-scratch/README.md) |
| 1:50 to 2:00 | Wrap-up |

## Hands-on: the sample lab (ready to use: read, run, change)
The [`session-07-agent-from-scratch`](../../labs/session-07-agent-from-scratch/README.md) lab is ready to use:
1. Read the agent loop (about 60 lines) and the three sales tools.
2. Run it **offline** with the scripted mock model, then with a real model.
3. Watch the agent find the underperforming store and explain why.
4. See the same tools exposed through an MCP server.
5. Measure **tool-selection accuracy** on a small test set.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| *Acme Outdoor* weekly sales (in the [lab](../../labs/session-07-agent-from-scratch/README.md)) | Synthetic retail data (6 stores, 4 categories, 12 weeks) with one store built to decline, so the agent has something real to find | Generated for the course (MIT) |
| [gretelai/synthetic_text_to_sql](https://huggingface.co/datasets/gretelai/synthetic_text_to_sql) (optional) | Questions paired with SQL queries across business domains, to discuss and test text-to-SQL tools | Apache 2.0 |

## Hugging Face, free tier
Not needed beyond the optional dataset. The lab runs offline, or on any OpenAI-compatible endpoint, including a free local model with Ollama.

## Readings and resources
- [HF Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction), unit 1: an agent from scratch.
- [MCP: introduction](https://modelcontextprotocol.io/docs/getting-started/intro) and the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).
- [Stanford CS329Z](https://cs329z.stanford.edu/), lecture 4 (tool use, function calling and MCP).

## Suggested pre-work (choose one)
- [DataCamp: Introduction to Model Context Protocol (MCP)](https://www.datacamp.com/courses/introduction-to-model-context-protocol-mcp) (3 h).
- [DeepLearning.AI: MCP, Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/).

> **Note for instructors:** the lab uses MCP Python SDK 2.x, where the server class is `MCPServer`. Many 2025 tutorials, including these short courses, use the 1.x name `FastMCP`.

## Evaluation habit
**Tool-selection accuracy** (did it call the right tool?) and **argument correctness** (with the right inputs?).

---

[← Session 6](../06-retrieval-augmented-generation/README.md) · [Overview](../../README.md) · [Session 8 →](../08-agent-harness-engineering/README.md)
