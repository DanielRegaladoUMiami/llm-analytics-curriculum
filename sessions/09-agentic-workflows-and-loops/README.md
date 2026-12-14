# Session 9 · Agentic workflows and loop engineering

*Module 3 · Agent Engineering: engineer the system* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 8](../08-agent-harness-engineering/README.md) · [Overview](../../README.md) · [Session 10 →](../10-building-and-deploying-ai-apps/README.md)

---

- **Why here:** With a reliable agent in hand, the question becomes how to organize work. Often the answer is **not** an agent.
- **Trend check:**
  - [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) is still the reference for workflow patterns.
  - [CS329Z](https://cs329z.stanford.edu/) L6 and L8 cover multi-agent systems and *why they fail*.
  - Loop engineering is emerging: [IBM](https://www.ibm.com/think/topics/loop-engineering) (Jul 2026), [LangChain](https://www.langchain.com/blog/the-art-of-loop-engineering) (Jun 2026), [DeepLearning.AI](https://www.deeplearning.ai/short-courses/loop-engineering-with-langchain-deep-agents/).
  - ⚠️ The evidence is still thin. [Lulla et al. (2026)](https://arxiv.org/abs/2608.21884) is about coding agents and finds no systematic evidence of benefits yet.
- **Key topics:**
  - **Workflows vs. agents**: when *not* to use an agent.
  - Patterns: prompt chaining, routing, parallelization, orchestrator-workers and evaluator-optimizer.
  - Multi-agent systems: when they help and why they fail.
  - Loops: success criteria, stop conditions, budgets, escalation and human-in-the-loop.
- **Hands-on (in-class mini experiment):** Solve one Acme Outdoor task three ways (deterministic pipeline, single agent, evaluator-optimizer loop) and compare accuracy, cost and latency.
- **Teaching sources:** the links above, plus the agent course syllabi in [benchmarks](../../docs/benchmarks.md).
- **Optional pre-work:** [DataCamp: Multi-Agent Systems with LangGraph](https://www.datacamp.com/courses/multi-agent-systems-with-langgraph).
- **Evaluation habit:** The comparison table *is* the evaluation. Is the extra complexity justified?

---

[← Session 8](../08-agent-harness-engineering/README.md) · [Overview](../../README.md) · [Session 10 →](../10-building-and-deploying-ai-apps/README.md)
