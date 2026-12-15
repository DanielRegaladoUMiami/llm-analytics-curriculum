# Session 4 · Evaluation foundations: how to know if it works

*Module 2 · Working with LLMs: engineer and measure the inputs and outputs* · 2 hours

[← Session 3](../03-apis-and-structured-outputs/README.md) · [Overview](../../README.md) · [Session 5 →](../05-prompt-and-context-engineering/README.md)

---

> **By the end of this session, students can** build a test set for an LLM task, choose the right metric for it, tell a real improvement from random noise, weigh quality against cost and speed, and present the result as a one-page scorecard a manager can act on.

## Why this session comes here
Every session after this one asks the same question: *is this change better?* A better prompt (session 5), retrieval (session 6), tools (session 7), an agent (sessions 8 and 9). Without a method, the answer is an impression from a few examples. This session gives that method **before** students start changing things, so the weekly evaluation habit has something behind it.

An evaluation does three jobs in a company: it helps **choose** between options (which model, which prompt, which design), it decides whether a system is **good enough to launch**, and it **catches** when quality drops. Industry data shows the gap: 87% of teams run evaluations, but only 12% are very confident they would catch a drop in quality (see [evidence](../../docs/evidence.md)).

This is also where business analytics students have an edge. Test sets, metrics and confidence intervals are things they already know from machine learning and statistics; here they apply them to a new kind of system. Session 11 returns to evaluation for what only makes sense once the full app exists: LLM judges, agents and monitoring.

## Key topics

**Why LLM systems need evaluation**
- The same input can give different outputs, and small wording changes can change results.
- A demo shows the best case; an evaluation shows the typical and the worst case.
- The three jobs of an evaluation: choose, decide to launch, catch regressions.
- Public benchmarks and leaderboards vs. your own task: why the top-ranked model may not be the best for you.

**Building a test set**
- Where examples come from: labeled datasets, real (anonymized) cases, edge cases, and examples written by people who know the business.
- Writing down what "correct" means **before** testing: labels or reference answers.
- **Dev set vs. test set:** improve prompts on the dev set, and use the test set only to report. The same overfitting idea students know from machine learning.
- How many examples: start with 20 to 50, grow to a few hundred for decisions that matter.
- Keeping it representative (every category, easy and hard cases, rare but costly cases) and versioning it together with the prompts.

**Choosing the metric for the task**

| Type of task | Business example | Metric |
|---|---|---|
| Classification and routing | Ticket category, news sentiment | Accuracy, precision, recall, F1, confusion matrix |
| Extraction and structured outputs | Fields from an email or invoice | Schema compliance rate, field-level accuracy |
| Short answers with one right answer | A number from an annual report | Exact match, or a tolerance rule |
| Open-ended text | Summaries, emails, chatbot answers | Rubrics scored by people or an LLM judge (introduced here, full treatment in session 11) |

- Not all errors cost the same: missing an urgent complaint is worse than flagging a calm one. Weight the metric by business cost.

**Quality is not the only number**
- Cost per task and per month at business volume.
- Latency: how long the user waits.
- Reliability: how often the call fails, times out, refuses or breaks the schema.
- **Quality per dollar:** a cheaper model that is 2 points less accurate may be the right business choice.

**Is the difference real? Statistics for LLM evaluation**
- Confidence intervals for accuracy, and the **bootstrap** as a simple, general way to get them.
- Worked example: 91% vs. 88% on 50 examples is noise, because each interval is about ±8 points. With 1,000 examples the interval shrinks to about ±2 points, and the same gap starts to mean something.
- **Paired comparisons:** score both versions on the same examples, which detects smaller differences.
- Run-to-run variance: run the same setup more than once; even at temperature 0, outputs are not always identical.
- Sample size: how many examples are needed to detect the difference that matters for the business.
- Multiple comparisons: trying 20 prompts and keeping the best one overstates its quality, which is why the test set stays untouched.

**Error analysis: read the failures**
- Read 20 to 50 failures by hand, group them into types, and fix the biggest group first.
- Some "errors" are in the test set itself (wrong or ambiguous labels): fix the data too.

**The evaluation loop and the scorecard**
- Change one thing → run on the dev set → read the failures → decide. Report on the test set only at milestones.
- A **one-page scorecard** for managers: quality with its confidence interval, cost per 1,000 tasks, latency, the top failure types, and a recommendation.
- Every team keeps this scorecard all semester, and each later session adds a row: prompts (5), retrieval (6), tools (7), agents (8 and 9), the deployed app (10), judges and monitoring (11), security (12).

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:15 | Hook: compare two models on 10 messages, then on 300, and see whether the winner holds |
| 0:15 to 0:55 | Concepts: test sets, metrics, cost and latency |
| 0:55 to 1:20 | Concepts: statistics and error analysis |
| 1:20 to 1:55 | Hands-on (below) |
| 1:55 to 2:00 | M2 briefing: the scorecard each team will keep |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/04-evaluation-foundations/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Take 27 bitext messages per category (297 in total) and split them into a dev set (99) and a test set (198), keeping every category in both.
2. Run the session 3 extraction with two models: a larger hosted model and a cheaper or local one (Ollama).
3. Compute accuracy, precision and recall per category, the confusion matrix, schema compliance, cost per 1,000 messages and average latency.
4. Bootstrap a 95% confidence interval for each model's accuracy and for the **paired difference** between them.
5. Read 20 errors, group them into types, and write one paragraph: *which model would you launch, and why?*
6. Fill in the scorecard template.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [bitext customer support dataset](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) | The same data as session 3, so students measure a task they already built. The true `category` and `intent` labels make every metric computable | CDLA-Sharing-1.0 |
| [PolyAI/banking77](https://huggingface.co/datasets/PolyAI/banking77) (homework 1B) | Students add a confidence interval to their prompting vs. fine-tuning comparison | CC BY 4.0 |

## Hugging Face, free tier
Downloading the dataset is free. Metrics and the bootstrap run with pandas and [scikit-learn](https://scikit-learn.org/stable/modules/model_evaluation.html), so no paid evaluation tool is needed. Model calls use the course's hosted provider and a free local model with Ollama.

## Readings and resources
- [Hamel Husain, *Your AI Product Needs Evals*](https://hamel.dev/blog/posts/evals/): the practical case for test sets and error analysis, from a practitioner.
- [Claude docs: *Define success criteria and build evaluations*](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests): how to turn "it should be good" into measurable criteria and test cases.
- [Eugene Yan, *Task-Specific LLM Evals that Do & Don't Work*](https://eugeneyan.com/writing/evals): which metrics work for classification, extraction and summarization.
- [scikit-learn: metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html): accuracy, precision, recall, F1 and the confusion matrix.
- For instructors: [Stanford CS329T syllabus](https://web.stanford.edu/class/cs329t/syllabus.html), a course built around evaluation, and [Stanford CS224N](https://web.stanford.edu/class/cs224n/), assignment 4 on LLM benchmarking and evaluation.

## Suggested pre-work
- Read Hamel Husain's post above (about 30 minutes) and bring one example of an AI tool that gave you a wrong answer.

## Suggested project checkpoint
**M2 is due at the end of this week:** a baseline on the team's own data (a Hub model vs. an API model), a structured output schema, a **dev set and a test set** (at least 20 test examples to start, grown during the semester), and the **first scorecard** with confidence intervals. Homework 1 is due too. See the [project guide](../../docs/project.md).

## Evaluation habit
This session builds the habit itself. From now on, every milestone reports its numbers **on the same test set, with a confidence interval**.

---

[← Session 3](../03-apis-and-structured-outputs/README.md) · [Overview](../../README.md) · [Session 5 →](../05-prompt-and-context-engineering/README.md)
