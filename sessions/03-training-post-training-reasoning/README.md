# Session 3 · Training, post-training and reasoning

*Module 1 · LLM Foundations: understand the model* · 2 hours

[← Session 2](../02-attention-and-transformers/README.md) · [Overview](../../README.md) · [Session 4 →](../04-apis-and-structured-outputs/README.md)

---

> **By the end of this session, students can** explain how a raw model becomes an assistant, why reasoning models cost more, and **decide whether a business problem calls for prompting, retrieval, tools or fine-tuning**.

## Why this session comes here
It closes "understand the model". Industry data shows that only about 1 in 10 teams fine-tune models (see [evidence](../../docs/evidence.md)), so the goal is **good judgment**, not training skills. This is the densest session: if time is short, move scaling laws to a reading.

## Key topics

**Pretraining: how a model learns language**
- Web-scale text, next-token prediction, and what "training" means in practice.
- Scaling laws in one picture: more data, parameters and compute give better models, at a steep cost.
- Why almost no company trains a model from scratch: cost, data and talent.

**Post-training: from raw model to assistant**
- Instruction tuning (supervised fine-tuning): teaching the model to follow instructions.
- Preference alignment (RLHF, DPO), as intuition: teaching the model which answers people prefer.
- Base model vs. instruct model: same knowledge, different behavior.

**Reasoning models**
- "Thinking before answering": chain of thought and test-time compute.
- How they are trained (reinforcement learning on problems with checkable answers), at intuition level.
- The trade-off: better accuracy on hard problems vs. higher cost and latency. When it is worth paying for.

**Fine-tuning for business**
- What fine-tuning is good for: consistent format or tone, narrow classification, smaller and cheaper models.
- What it is **not** good for: adding new knowledge (that is what retrieval is for).
- Full fine-tuning vs. parameter-efficient fine-tuning (LoRA), in one slide.
- Data needs and privacy risks of training on company data.

**The decision ladder** (used all semester)
- Prompt → add knowledge (retrieval) → add tools → fine-tune → train. Climb only when the step below fails.

**How models are compared**
- Benchmarks and leaderboards, and why they rarely predict performance on *your* task.
- Open-weight model licenses and what they allow commercially.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:50 | Concepts: pretraining and post-training |
| 0:50 to 1:05 | Instructor demo: [nanochat](https://github.com/karpathy/nanochat), one repository that shows the whole pipeline from pretraining to chat model |
| 1:05 to 1:45 | Hands-on (below) and reasoning models |
| 1:45 to 2:00 | Decision-ladder exercise on three business cases |

## Suggested hands-on (notebook to be built: students read, run and change it; no coding from scratch)
1. Ask the same five questions to a small **base** model and its **instruct** version from the Hub. Compare the answers.
2. Ask a reasoning and a non-reasoning model the same business math problem. Compare accuracy, length and cost.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [PolyAI/banking77](https://huggingface.co/datasets/PolyAI/banking77) (for homework 1B) | Intent classification is a typical narrow task where fine-tuning can beat prompting on cost | CC BY 4.0 |

## Hugging Face, free tier
Downloading small models, running them in free [Google Colab](https://research.google.com/colaboratory/faq.html), and pushing a fine-tuned model to your own Hub account are all free. Free accounts get 100 GB of private storage. GPU availability on free Colab is not guaranteed, so the notebooks use very small models.

## Readings and resources
- [Stanford CME 295](https://cme295.stanford.edu/syllabus/), lectures 3 and 4.
- [Raschka slides: *From Conventional LLMs to Reasoning Models to Agents*](https://sebastianraschka.com/pdf/slides/2026-08-llms-to-reasoning-to-agents.pdf) (Aug 2026).
- [rasbt/reasoning-from-scratch](https://github.com/rasbt/reasoning-from-scratch): code for Raschka's book on reasoning models.
- [HF LLM Course, chapter 11](https://huggingface.co/learn/llm-course/chapter11/1) (supervised fine-tuning and LoRA) and [chapter 12](https://huggingface.co/learn/llm-course/chapter12/1) (reasoning models).
- [Hugging Face smol course](https://huggingface.co/learn/smol-course/unit0/1): small, free fine-tuning lessons.

## Suggested pre-work
- [DataCamp: Introduction to LLMs in Python](https://www.datacamp.com/courses/introduction-to-llms-in-python) (3 h).

## Suggested homework 1B (due end of week 2, with 1A)
**Prompting vs. fine-tuning on a business task.** Using a notebook based on the smol course (to be built):
- classify 200 banking77 queries by prompting a small model;
- fine-tune a small model on a few thousand labeled queries;
- compare accuracy, time and estimated cost, and recommend one option in a half-page memo.

## Evaluation habit
Use the decision ladder on a case: *which rung would you try first, and what number would tell you to climb?*

---

[← Session 2](../02-attention-and-transformers/README.md) · [Overview](../../README.md) · [Session 4 →](../04-apis-and-structured-outputs/README.md)
