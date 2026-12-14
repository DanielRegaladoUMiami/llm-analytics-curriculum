# Session 8 · Agent harness engineering

*Module 3 · Agent Engineering: engineer the system* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 7](../07-tool-calling-agent-loop-mcp/README.md) · [Overview](../../README.md) · [Session 9 →](../09-agentic-workflows-and-loops/README.md)

---

- **Why here:** It turns the bare loop from session 7 into a reliable system. The same model inside a better harness gives a much better system.
- **Trend check:**
  - [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/) (Feb 2026).
  - Anthropic: [Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) and [Harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps).
  - CME 295 L7 ("harness optimization") and CS329Z L5 ("agent harnesses").
- **Key topics:**
  - The harness components: instructions, context management, tool registry, memory, state, execution environment, permissions and guardrails, evaluation hooks, error handling and retries, observability.
  - **Frameworks are partial harnesses.** Teach one, [LangGraph](https://docs.langchain.com), now at [v1.0](https://blog.langchain.com/langchain-langgraph-1dot0), and compare it with the session 7 code to show what the framework hides.
- **Hands-on:** Port the session 7 agent to LangGraph, then add persistent state, a read-only permission check, retries and tracing.
- **Teaching sources:**
  - The OpenAI and Anthropic articles above
  - [Martin Fowler: Harness Engineering, first thoughts](https://www.martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html)
  - [DeepLearning.AI: Agent Harness Engineering](https://www.deeplearning.ai/short-courses/agent-harness-engineering/) (about 1 h)
- **Pre-work:** [DeepLearning.AI: AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/).
- **Evaluation habit:** Task completion rate, plus traces read by hand.

### Project checkpoint
Milestone **M4** is due at the end of this week. See the [project guide](../../docs/project.md).

---

[← Session 7](../07-tool-calling-agent-loop-mcp/README.md) · [Overview](../../README.md) · [Session 9 →](../09-agentic-workflows-and-loops/README.md)
