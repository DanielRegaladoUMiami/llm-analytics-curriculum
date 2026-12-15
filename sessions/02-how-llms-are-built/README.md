# Session 2 · How LLMs are built: the transformer, training and reasoning

*Module 1 · LLM Foundations: understand the model* · 2 hours

[← Session 1](../01-intro-to-llms/README.md) · [Overview](../../README.md) · [Session 3 →](../03-apis-and-structured-outputs/README.md)

---

> **By the end of this session, students can** describe how a transformer turns text into a prediction, explain how a raw model becomes an assistant and why reasoning models cost more, and **decide whether a business problem calls for prompting, retrieval, tools or fine-tuning**.

## Why this session comes here
Students should see how the model works before an API hides it. This one session covers what many courses spread over two or three lectures (the architecture, then training), because **business analytics students need a mental model, not the math**, and because only about 1 in 10 teams ever post-trains a model (see [evidence](../../docs/evidence.md)). The focus is intuition and visuals; the equations live in an optional appendix. The session ends with the **decision ladder**, the rule students will use all semester.

## Key topics

**Part 1 · From text to a prediction**

*From words to meaning in context*
- Embeddings recap, and why one vector per word is not enough ("bank" of a river vs. a bank account).
- Attention as a **weighted lookup**: each word asks a question (query), the other words offer labels (keys) and content (values). Analogy: a search engine inside the sentence.
- **Self-attention**: every word looks at every other word to update its meaning.
- **Causal masking**: a GPT cannot peek at future words, which is why it writes left to right.
- **Multi-head attention**: several "perspectives" at once (grammar, topic, who-refers-to-whom).
- **Positional information**: how the model knows word order.

*The transformer, as one diagram*
- Attention + feed-forward layer + shortcuts (residual connections) + normalization, stacked many times.
- What "a 7-billion-parameter model" means and why size matters.
- GPT end to end: text → tokens → embeddings → transformer blocks → probabilities for the next token → sampling.

*Architecture choices that show up in business decisions*
- Why long context is expensive (attention grows with the length of the text).
- Encoder models (BERT-style, good for classification and embeddings) vs. decoder models (GPT-style, good for generation).
- Mixture-of-experts in one slide: big models that only use part of themselves per token.

**Part 2 · From a raw model to an assistant**

*Pretraining: how a model learns language*
- Web-scale text and one objective: make the right next token more likely.
- Scaling laws in one picture: more data, parameters and compute give better models, at a steep cost.
- Why almost no company trains a model from scratch: cost, data and talent.

*Post-training*
- Instruction tuning (supervised fine-tuning): teaching the model to follow instructions.
- Preference alignment (RLHF, DPO), as intuition: teaching the model which answers people prefer.
- Base model vs. instruct model: same knowledge, different behavior.

*Reasoning models*
- "Thinking before answering": chain of thought and test-time compute.
- How they are trained (reinforcement learning on problems with checkable answers), at intuition level.
- The trade-off: better accuracy on hard problems vs. higher cost and latency. When it is worth paying for.

*Fine-tuning for business*
- What it is good for: consistent format or tone, narrow classification, smaller and cheaper models.
- What it is **not** good for: adding new knowledge (that is what retrieval is for).
- Full fine-tuning vs. parameter-efficient fine-tuning (LoRA), in one slide.
- Data needs and privacy risks of training on company data.

**The decision ladder** (used all semester)
- Prompt → add knowledge (retrieval) → add tools → fine-tune → train. Climb only when the step below fails **on a measured test**, which is what session 4 teaches.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:15 | Interactive demo with [Transformer Explainer](https://github.com/poloclub/transformer-explainer): type a sentence, watch the next-token probabilities change |
| 0:15 to 0:50 | Part 1: from text to a prediction, with visuals |
| 0:50 to 1:25 | Part 2: from a raw model to an assistant, with a 5-minute look at [nanochat](https://github.com/karpathy/nanochat), one repository that shows the whole pipeline from pretraining to chat model |
| 1:25 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Decision ladder on three business cases, and homework 1 briefing |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/02-how-llms-are-built/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Compute attention by hand on three toy word vectors, then plot GPT-2's real attention weights for a business sentence as a heat map. Change the layer, the head and the sentence.
2. Ask the same five questions to a small **base** model and its **instruct** version from the Hub. Compare the answers and explain the difference with post-training.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| Sample text from the [Raschka repository](https://github.com/rasbt/LLMs-from-scratch) (in class and homework 1A) | The session is about the mechanism, so a short text is enough | Public domain text |
| [PolyAI/banking77](https://huggingface.co/datasets/PolyAI/banking77) (homework 1B) | Intent classification is a typical narrow task where fine-tuning can beat prompting on cost | CC BY 4.0 |

## Hugging Face, free tier
Downloading small models, running them in free [Google Colab](https://research.google.com/colaboratory/faq.html) or on a laptop, and pushing a fine-tuned model to your own Hub account are all free. Free accounts get 100 GB of private storage. GPU access on free Colab is not guaranteed, so the notebooks use very small models.

## Readings and resources
- [3Blue1Brown, *Attention in transformers, visually explained*](https://www.3blue1brown.com/lessons/attention).
- [Transformer Explainer](https://github.com/poloclub/transformer-explainer): an interactive GPT-2 in the browser.
- [LLM Visualization](https://github.com/bbycroft/llm-viz): a 3D walk through a GPT, step by step.
- Raschka, *Build a Large Language Model (From Scratch)*, chapters 3 to 5 ([code](https://github.com/rasbt/LLMs-from-scratch)).
- [Raschka slides: *From Conventional LLMs to Reasoning Models to Agents*](https://sebastianraschka.com/pdf/slides/2026-08-llms-to-reasoning-to-agents.pdf) (Aug 2026), and [rasbt/reasoning-from-scratch](https://github.com/rasbt/reasoning-from-scratch).
- [HF LLM Course, chapter 11](https://huggingface.co/learn/llm-course/chapter11/1) (supervised fine-tuning and LoRA) and [chapter 12](https://huggingface.co/learn/llm-course/chapter12/1) (reasoning models).
- [Hugging Face smol course](https://huggingface.co/learn/smol-course/unit0/1): small, free fine-tuning lessons.
- For instructors: [Stanford CME 295](https://cme295.stanford.edu/syllabus/), lectures 1 to 4.
- Optional, for students who want to go deeper: [Karpathy, Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html), "Let's build GPT".

## Suggested pre-work
- [DataCamp: Introduction to LLMs in Python](https://www.datacamp.com/courses/introduction-to-llms-in-python) (3 h).

## Suggested homework 1 (released today, due end of week 2)
**Two guided notebooks, not coding from scratch.** The same for everyone.

**1A · A small GPT** ([notebook](homework-1a-small-gpt.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/02-how-llms-are-built/homework-1a-small-gpt.ipynb)). Students run a small GPT built from Raschka's code (chapters 4 and 5) and train it briefly on the sample text, then:
- change two settings (for example, number of layers and training steps) and report what happens to quality and training time;
- write one paragraph explaining each component of the model **in business language**, as if to a manager.

The book's code runs on a regular laptop; no GPU is needed.

**1B · Prompting vs. fine-tuning on a business task** ([notebook](homework-1b-prompting-vs-fine-tuning.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/02-how-llms-are-built/homework-1b-prompting-vs-fine-tuning.ipynb)):
- classify 200 banking77 queries by prompting a small model;
- fine-tune a small model (DistilBERT) on 3,000 labeled queries;
- compare accuracy (with a confidence interval, from session 4), time and estimated cost, and recommend one option in a half-page memo.

## Suggested project checkpoint
**M1 is due at the end of this week.** See the [project guide](../../docs/project.md).

## Evaluation habit
Use the decision ladder on a case: *which rung would you try first, and what number would tell you to climb?* Session 4 shows how to get that number and how to trust it.

---

[← Session 1](../01-intro-to-llms/README.md) · [Overview](../../README.md) · [Session 3 →](../03-apis-and-structured-outputs/README.md)
