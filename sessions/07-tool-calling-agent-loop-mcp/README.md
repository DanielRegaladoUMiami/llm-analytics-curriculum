# Session 7 · Tool calling, the agent loop and MCP

*Module 3 · Agent Engineering: engineer the system* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 6](../06-retrieval-augmented-generation/README.md) · [Overview](../../README.md) · [Session 8 →](../08-agent-harness-engineering/README.md)

---

- **Why here:** Everything so far (structured outputs, context, retrieval) can become a **tool**. Students realize they already have the building blocks of an agent.
- **Trend check:** [CS329Z](https://cs329z.stanford.edu/) builds tool use and the agent loop from scratch before frameworks, and covers function calling and MCP in the same lecture (L4). MCP is now vendor neutral under the Linux Foundation's [Agentic AI Foundation](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/).
- **Key topics:**
  - Function calling and tool schemas.
  - The agent loop: reason, act, observe.
  - State, termination conditions and ReAct.
  - **MCP:** clients, servers, tools, resources and prompts.
- **Hands-on:**
  1. An agent from scratch in about 100 lines of Python, with no framework.
  2. Wrap a SQL or pandas query on sales data as a tool.
  3. Expose it through a minimal MCP server built with the [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk).
- **Teaching sources:**
  - [HF Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction), Unit 1 (an agent from scratch)
  - [MCP documentation](https://modelcontextprotocol.io)
  - [CS329Z](https://cs329z.stanford.edu/) L4
- **Pre-work (choose one):**
  - [DataCamp: Introduction to MCP](https://www.datacamp.com/courses/introduction-to-model-context-protocol-mcp)
  - [DeepLearning.AI: MCP, Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/)
- **Evaluation habit:** Tool selection accuracy and argument correctness.

### Sample lab
A runnable version of this session's hands-on is in [`labs/session-07-agent-from-scratch`](../../labs/session-07-agent-from-scratch/README.md): an agent in plain Python, the same tools exposed through MCP, and an offline mock model so it runs without an API key.

---

[← Session 6](../06-retrieval-augmented-generation/README.md) · [Overview](../../README.md) · [Session 8 →](../08-agent-harness-engineering/README.md)
