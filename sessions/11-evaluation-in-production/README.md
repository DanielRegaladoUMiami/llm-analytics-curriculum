# Session 11 · Evaluating LLM apps and agents: judges, observability and reliability

*Module 4 · AI Application Engineering: evaluate and ship the solution* · 2 hours

[← Session 10](../10-building-and-deploying-ai-apps/README.md) · [Overview](../../README.md) · [Session 12 →](../12-enterprise-ai-governance/README.md)

---

> **By the end of this session, students can** evaluate open-ended answers, RAG and agents, use an LLM as a judge without fooling themselves, and monitor an app after launch so that a drop in quality is caught before users notice.

## Why this session comes here
[Session 4](../04-evaluation-foundations/README.md) taught the foundations (test sets, metrics, confidence intervals, error analysis) on tasks with one right answer. Now the system is complete and deployed (session 10), so this session covers what is harder and only makes sense at this point: **open-ended answers, multi-step agents, and life after launch**.

It is also **the most valuable session for the job market**: 87% of teams run evaluations and 70% use LLM judges, but only 12% are very confident they would catch a drop in quality (see [evidence](../../docs/evidence.md)). Business analytics students already have the statistics this requires.

## Key topics

**From foundations to full systems**
- What carries over from session 4: dev and test sets, metrics, confidence intervals, error analysis, the scorecard.
- What is new: answers with no single right version, many steps per task, and real users after launch.

**Metrics by layer** (the first two rows were covered in session 4)

| Layer | What to measure |
|---|---|
| Structured outputs | Schema compliance, field accuracy |
| Classification and routing | Accuracy, precision and recall, confusion matrix |
| RAG | Retrieval recall@k, faithfulness, answer relevance |
| Tool calling | Tool selection, argument correctness |
| Agents | Task completion, the path taken (trajectory), steps and cost per task |
| Business app | Cost per task, latency, user satisfaction, business value |

**LLM-as-judge**
- When to use it: open-ended answers where exact checks do not work.
- Writing the rubric: simple pass/fail criteria are easier to trust than 1-to-10 scales.
- Pairwise comparisons: "which of these two answers is better?"
- Known biases: position, length, a model favoring its own style.
- **Calibrating the judge** against a sample of human labels, and deciding when it can be trusted.

**Human evaluation**
- Who labels (people who know the business), labeling guidelines, and agreement between raters (Cohen's kappa in one slide).

**Evaluating RAG**
- Retrieval: did we find the right passage (recall@k)?
- Generation: is the answer supported by the passage (faithfulness), and does it answer the question (relevance)?
- Always report the two separately, so the team knows which part to fix.

**Evaluating agents**
- The outcome: was the task completed?
- The path (trajectory): right tools, right order, wasted steps, arguments that were wrong.
- Cost and steps per task, and safety: did the agent try something it was not allowed to do?

**Observability**
- Tracing every request: inputs, context, tool calls, outputs, cost and latency, with the framework's tracing (session 8).
- Using traces for error analysis: the same "read the failures" habit from session 4, on real traffic.

**Reliability after launch**
- Monitoring quality, cost and latency over time; drift when user questions change or the provider updates the model.
- **Regression tests**: rerun the test set whenever a prompt, model or tool changes, like unit tests for software.
- Online signals: thumbs up or down, escalations to a human, A/B tests with real users.
- The flywheel: every production failure becomes a new test example.
- Adversarial testing (red-teaming), continued in session 12.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:10 | Recap: what carries over from session 4 |
| 0:10 to 1:00 | Concepts: judges, human labels, RAG and agent evaluation |
| 1:00 to 1:20 | Concepts: observability, monitoring and regression tests |
| 1:20 to 1:55 | Hands-on (below) |
| 1:55 to 2:00 | Final report briefing |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/11-evaluation-in-production/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Answer 30 FinanceBench questions from their evidence passages, and score the answers with an LLM judge.
2. Hand-label 20 answers and measure how often the judge agrees with the humans.
3. Score the session 8 agent's trajectories on Acme Outdoor questions: right tools, right order, steps used.
4. Change one prompt and run a regression test: compare before and after with the paired bootstrap from session 4.
5. Apply the same pipeline to the team's own app.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [PatronusAI/financebench](https://huggingface.co/datasets/PatronusAI/financebench) | 150 questions with reference answers and evidence: a ready-made golden set | CC BY-NC 4.0 |
| *Acme Outdoor* weekly sales (from the [session 7 lab](../../labs/session-07-agent-from-scratch/README.md)) | Questions with known answers, so agent trajectories can be checked | Generated for the course (MIT) |
| The team's own test set | Built since session 4 | Team's |

## Hugging Face, free tier
Downloading the dataset is free. Judging runs on the course's hosted provider or on a free local model.

## Readings and resources
- [Anthropic: *Demystifying evals for AI agents*](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents): how to evaluate multi-step agents.
- [Stanford CS329T syllabus](https://web.stanford.edu/class/cs329t/syllabus.html): a whole course on building and evaluating agentic systems.
- [Stanford CME 295](https://cme295.stanford.edu/syllabus/), lecture 8 (LLM-as-a-judge and agent evaluation).
- [HF Agents Course, bonus unit 2](https://huggingface.co/learn/agents-course/bonus-unit2/introduction): observability and evaluation of agents.

## Suggested pre-work
- [DeepLearning.AI: Evaluating AI Agents](https://www.deeplearning.ai/short-courses/evaluating-ai-agents/) (Arize, about 2 h 40 min).

## Evaluation habit
This session applies the habit to the whole system. The final report must include at least one metric per layer the project uses, each with a confidence interval, and, if the project produces open-ended answers, a judge checked against human labels.

---

[← Session 10](../10-building-and-deploying-ai-apps/README.md) · [Overview](../../README.md) · [Session 12 →](../12-enterprise-ai-governance/README.md)
