# Session 11 · Evaluation, observability and reliability

*Module 4 · AI Application Engineering: evaluate and ship the solution* · 2 hours

[← Session 10](../10-building-and-deploying-ai-apps/README.md) · [Overview](../../README.md) · [Session 12 →](../12-enterprise-ai-governance/README.md)

---

> **By the end of this session, students can** build a test set, choose the right metric for each part of an LLM system, use an LLM as a judge without fooling themselves, compare two versions with statistics, and monitor an app after launch.

## Why this session comes here
It brings together the evaluation habit practiced every week. It is also **the most valuable session for the job market**: 87% of teams run evaluations, but only 12% are very confident they would catch a drop in quality (see [evidence](../../docs/evidence.md)). Business analytics students already have the statistics this requires.

## Key topics

**Why evaluation decides success**
- A demo shows the best case; an evaluation shows the typical and worst case.

**Building a test set**
- Golden examples, edge cases and real user questions.
- How many examples are enough, and keeping the set representative.
- Versioning the test set together with the prompts.

**Metrics by layer**

| Layer | What to measure |
|---|---|
| Structured outputs | Schema compliance, field accuracy |
| Classification and routing | Accuracy, precision and recall, confusion matrix |
| RAG | Retrieval recall@k, faithfulness, answer relevance |
| Tool calling | Tool selection, argument correctness |
| Agents | Task completion, the path taken (trajectory), steps used |
| Business app | Cost per task, latency, user satisfaction, business value |

**LLM-as-judge**
- Rubrics and pairwise comparisons.
- Known biases: position, length, a model favoring its own style.
- Calibrating the judge against a sample of human labels.

**Human evaluation**
- Labeling guidelines and agreement between raters.

**Statistics for comparing systems**
- Confidence intervals and the bootstrap.
- Is version B really better than A, or is it noise? Small samples and multiple comparisons.

**Observability and reliability in production**
- Tracing and logging every request.
- Monitoring quality, cost and latency over time; drift when the data or the model changes.
- Regression tests when a prompt or model changes.
- Adversarial testing (red-teaming), continued in session 12.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 1:00 | Concepts above |
| 1:00 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Final report briefing |

## Suggested hands-on (notebook to be built: read, run, change)
1. Score the session 6 RAG assistant on FinanceBench questions with exact checks and with an LLM judge.
2. Hand-label 20 answers and measure how often the judge agrees with the humans.
3. Compare two versions of the assistant with a bootstrap confidence interval.
4. Apply the same pipeline to the team's own test set.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [PatronusAI/financebench](https://huggingface.co/datasets/PatronusAI/financebench) | 150 questions with reference answers and evidence: a ready-made golden set | CC BY-NC 4.0 |
| The team's own test set | Built since session 4 | Team's |

## Hugging Face, free tier
Downloading the dataset is free. Judging runs on the course's hosted provider or on a free local model.

## Readings and resources
- [Stanford CS329T syllabus](https://web.stanford.edu/class/cs329t/syllabus.html): a whole course on building and evaluating agentic systems.
- [Stanford CME 295](https://cme295.stanford.edu/syllabus/), lecture 8 (LLM-as-a-judge and agent evaluation).
- [Stanford CS224N](https://web.stanford.edu/class/cs224n/), assignment 4 on LLM benchmarking and evaluation.
- [HF Agents Course, bonus unit 2](https://huggingface.co/learn/agents-course/bonus-unit2/introduction): observability and evaluation of agents.

## Suggested pre-work
- [DeepLearning.AI: Evaluating AI Agents](https://www.deeplearning.ai/short-courses/evaluating-ai-agents/) (Arize, about 2 h 40 min).

## Evaluation habit
This session **is** the evaluation habit, applied to the whole system. The final report must include at least one metric per layer the project uses.

---

[← Session 10](../10-building-and-deploying-ai-apps/README.md) · [Overview](../../README.md) · [Session 12 →](../12-enterprise-ai-governance/README.md)
