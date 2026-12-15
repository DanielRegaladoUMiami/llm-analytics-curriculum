# Session 9 · Agentic workflows and loop engineering

*Module 3 · Agent Engineering: engineer the system* · 2 hours

[← Session 8](../08-agent-harness-engineering/README.md) · [Overview](../../README.md) · [Session 10 →](../10-building-and-deploying-ai-apps/README.md)

---

> **By the end of this session, students can** map a business process to the right level of AI autonomy, choose among the standard workflow patterns, and decide with data whether an agent is worth its extra cost.

## Why this session comes here
With a reliable agent in hand, the question becomes how to organize the work. **Often the answer is not an agent**: 80% of production cases use predefined workflows, and Gartner expects over 40% of agent projects to be canceled by 2027 (see [evidence](../../docs/evidence.md)). This is where business analytics students shine: process mapping, cost-benefit and measurement.

## Key topics

**The autonomy spectrum**
- Single call → chain of calls → workflow → agent → multi-agent system.
- More autonomy = more flexibility, but also more cost, latency and unpredictability.
- **When not to use an agent**: stable processes with known steps.

**Workflow patterns** (Anthropic's reference list)
- **Prompt chaining**: fixed steps, each feeding the next.
- **Routing**: classify the input, then send it to the right handler.
- **Parallelization**: split a job, or ask several times and vote.
- **Orchestrator and workers**: one model plans, others execute.
- **Evaluator and optimizer**: one model drafts, another critiques, repeat.

**Feedback loops ("loop engineering")**
- Success criteria a machine can check.
- Verifiers and evaluators inside the loop.
- Stop conditions, budgets (steps, tokens, money) and escalation to a person.
- Where the term comes from, and a caveat: it is spreading in industry ([IBM](https://www.ibm.com/think/topics/loop-engineering), [LangChain](https://www.langchain.com/blog/the-art-of-loop-engineering)), but the only empirical study so far ([Lulla et al., 2026](https://arxiv.org/abs/2608.21884)) is about coding agents and finds no systematic evidence of benefits yet.

**Multi-agent systems**
- When several specialized agents help, and why they often fail: coordination, cost, errors that compound.

**Designing for people**
- Human-in-the-loop checkpoints and handoffs.
- Mapping an existing business process (as in a process diagram) to a workflow before writing any prompt.

**Measuring the choice**
- Accuracy, cost per task, latency and the number of human interventions.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:15 | Exercise: map a customer-support process on the whiteboard |
| 0:15 to 1:05 | Concepts above |
| 1:05 to 1:50 | Hands-on mini experiment (below) |
| 1:50 to 2:00 | Debrief: when is the agent worth it? |

## Hands-on: [a mini experiment, in the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/09-agentic-workflows-and-loops/notebook.ipynb)
Students read, run and change it; no coding from scratch.
Handle 50 customer support messages (100 if time allows) three ways:
1. **A fixed workflow**: classify → route → draft a reply from a template.
2. **A single agent** with the same tools.
3. **An evaluator-optimizer loop**: draft, critique against a checklist, revise.

Compare accuracy (routing vs. the true labels), cost per message, latency and how often a human would need to step in. Recommend one design, with numbers.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [bitext customer support dataset](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) | Customer messages with true categories and intents (so routing accuracy can be measured) and sample responses (useful for the evaluator's checklist) | CDLA-Sharing-1.0 |

## Hugging Face, free tier
Downloading the dataset is free. The experiment runs on the course's hosted provider or on a free local model.

## Readings and resources
- [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents): the reference for workflow patterns.
- [LangChain: The art of loop engineering](https://www.langchain.com/blog/the-art-of-loop-engineering) and [IBM: What is loop engineering?](https://www.ibm.com/think/topics/loop-engineering).
- [Lulla et al. (2026), Loop Engineering](https://arxiv.org/abs/2608.21884) and [Measuring Agents in Production](https://arxiv.org/html/2512.04123v3): what the evidence says.
- [DeepLearning.AI: Loop Engineering with LangChain Deep Agents](https://www.deeplearning.ai/short-courses/loop-engineering-with-langchain-deep-agents/) (about 1 h 15 min).
- [Stanford CS329Z](https://cs329z.stanford.edu/), lectures 6 and 8 (design patterns, multi-agent systems and why they fail).

## Suggested pre-work (optional)
- [DataCamp: Multi-Agent Systems with LangGraph](https://www.datacamp.com/courses/multi-agent-systems-with-langgraph).

## Evaluation habit
The comparison table **is** the evaluation: *is the extra complexity worth it, in accuracy per dollar?*

---

[← Session 8](../08-agent-harness-engineering/README.md) · [Overview](../../README.md) · [Session 10 →](../10-building-and-deploying-ai-apps/README.md)
