# Session 8 · Agent harness engineering

*Module 3 · Agent Engineering: engineer the system* · 2 hours

[← Session 7](../07-tool-calling-agent-loop-mcp/README.md) · [Overview](../../README.md) · [Session 9 →](../09-agentic-workflows-and-loops/README.md)

---

> **By the end of this session, students can** list what surrounds a model in a reliable AI system, explain why the same model can perform very differently in two products, and add state, permissions, retries and tracing to an agent with a framework.

## Why this session comes here
The bare loop from session 7 works in a demo but breaks in real use. The "harness" is everything around the model that makes it reliable. Industry data shows that **production reliability comes from simple, controllable design**, so this session frames the harness as reliability engineering, a familiar idea for analytics students who already think about data quality and controls.

## Key topics

**Model + harness = system**
- Why the same model can be excellent in one product and poor in another.
- Recent industry thinking: OpenAI, Anthropic and Martin Fowler's writing on harnesses (readings below).

**The parts of a harness**
- **Instructions**: system prompts and reusable instruction files ("skills").
- **Context management**: what to keep, summarize or drop as a task grows.
- **Tool registry**: which tools exist, with their descriptions and permissions.
- **Memory**: short-term (this task) and long-term (facts saved across sessions).
- **State and checkpoints**: resuming after a failure instead of starting over.
- **Execution environment**: where tools run, and sandboxing.
- **Permissions and guardrails**: read-only by default, allow-lists, input and output checks.
- **Human approval** before risky actions.
- **Error handling and retries**.
- **Budgets**: maximum steps, tokens and money per task.
- **Observability**: traces of every step, so failures can be explained.
- **Evaluation hooks**: checks that run on every output.

**Frameworks as ready-made harnesses**
- [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) in one diagram: a graph of steps (nodes), paths (edges) and shared state. LangChain v1 is now built on top of it.
- When a framework helps (state, retries, tracing out of the box) and when it hurts (hidden complexity, harder debugging).

**Reliability mindset**
- Common agent failure modes: loops, the wrong tool, invented arguments, silent partial failures.
- Reading a trace to find the root cause.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:55 | Concepts: the parts of a harness, with a real trace |
| 0:55 to 1:10 | Concepts: frameworks |
| 1:10 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Project checkpoint briefing |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/08-agent-harness-engineering/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Open the session 7 agent next to its LangGraph version. Map each part of the plain-Python loop to the framework.
2. Add, one at a time: tracing, persistent state, a read-only permission check, a retry on tool errors, and a step budget.
3. Break it on purpose (a tool that fails, a confusing question) and use the trace to explain what happened.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| *Acme Outdoor* weekly sales (from the [session 7 lab](../../labs/session-07-agent-from-scratch/README.md)) | Same data and tools as session 7, so the only change students see is the harness | Generated for the course (MIT) |

## Hugging Face, free tier
Not needed in this session.

## Readings and resources
- [OpenAI: Harness engineering](https://openai.com/index/harness-engineering/) (Feb 2026).
- [Anthropic: Effective harnesses for long-running agents](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents) (Nov 2025) and [Harness design for long-running apps](https://anthropic.com/engineering/harness-design-long-running-apps) (Mar 2026).
- [Martin Fowler: Harness Engineering, first thoughts](https://www.martinfowler.com/articles/exploring-gen-ai/harness-engineering-memo.html) (Feb 2026).
- [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) and the [LangChain and LangGraph v1.0 announcement](https://www.langchain.com/blog/langchain-langgraph-1dot0).
- [DeepLearning.AI: Agent Harness Engineering](https://www.deeplearning.ai/short-courses/agent-harness-engineering/) (about 1 h).

## Suggested pre-work
- [DeepLearning.AI: AI Agents in LangGraph](https://www.deeplearning.ai/short-courses/ai-agents-in-langgraph/).

## Suggested project checkpoint
**M4 is due at the end of this week:** an agent with tools over the team's own data, a minimal MCP server, and a harness (state, guardrails, tracing). See the [project guide](../../docs/project.md).

## Evaluation habit
**Task completion rate** on the test set, plus five traces read by hand.

---

[← Session 7](../07-tool-calling-agent-loop-mcp/README.md) · [Overview](../../README.md) · [Session 9 →](../09-agentic-workflows-and-loops/README.md)
