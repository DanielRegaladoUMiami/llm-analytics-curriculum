# Session 1 · Introduction to LLMs and the ecosystem

*Module 1 · LLM Foundations: understand the model* · 2 hours

[← Overview](../../README.md) · [Session 2 →](../02-how-llms-are-built/README.md)

---

> **By the end of this session, students can** explain in plain business language what an LLM does, why its answers vary and sometimes fail, what drives its cost, and where it creates value in a company.

## Why this session comes first
It gives everyone the same vocabulary before any technical detail, connects LLMs to the machine learning students already know (classification, regression, features), and launches the course project on day one.

## Key topics

**What an LLM is**
- Next-token prediction: an LLM is a very large model that predicts the next piece of text.
- Generative vs. predictive models: how an LLM relates to the classifiers and regressions students already know.
- Foundation models: one model, many tasks (summarize, classify, extract, draft, answer, act).

**How we got here, in 20 minutes**
- Rules and keyword search → statistical NLP → word embeddings → transformers (2017) → foundation models → chat assistants → agents.

**The building blocks students will hear about all semester**
- **Tokens and tokenization:** why "tokens", not words, drive both cost and limits.
- **Embeddings:** text as numbers, so that similar meanings sit close together. The bridge to clustering and features from earlier courses.
- **The context window:** how much the model can "see" at once.
- **Sampling and temperature:** why the same question can get different answers.

**What LLMs are good and bad at**
- Strengths: language, summarizing, drafting, extracting, classifying with few examples.
- Limits: hallucinations, knowledge cutoff, arithmetic and exact counting, bias, sensitivity to wording.

**The landscape**
- Closed models (served by an API) vs. open-weight models (downloadable).
- Main model families and providers, and the **Hugging Face Hub** as the "GitHub of models and datasets".
- Cost and speed basics: price per million tokens, and why that matters at business scale.

**Where LLMs create value in business**
- A use-case map: generate, summarize, extract, classify, search, act.
- First look at responsible use: never paste confidential or personal data into a public tool.

**Course map and project kickoff**

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:15 | Hook: one business task done three ways (by hand, with classic ML, with an LLM) |
| 0:15 to 1:05 | Concepts above |
| 1:05 to 1:45 | Hands-on (below) |
| 1:45 to 2:00 | Project kickoff and Hugging Face accounts |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/01-intro-to-llms/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Tokenize a few customer messages and count tokens. Estimate the cost of processing 100,000 of them.
2. Turn 2,000 banking customer queries into embeddings with a free model from the Hub, then find the most similar queries to a new one. Visualize the clusters.
3. Label queries with no training (zero-shot), by comparing each query with the names of the intents, and measure accuracy against the real labels.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [PolyAI/banking77](https://huggingface.co/datasets/PolyAI/banking77) | 13,083 real-style banking customer queries labeled with 77 intents. Short texts, a clear business setting, and labels to check against | CC BY 4.0 |

## Hugging Face, free tier
Everything in this session is free: browsing the Hub, downloading a dataset and an embedding model, and running them in [Google Colab](https://research.google.com/colaboratory/faq.html) or on a laptop.

## Readings and resources
- [HF LLM Course, chapter 1](https://huggingface.co/learn/llm-course/chapter1/1): what transformers can do, with no math.
- [3Blue1Brown, *But what is a GPT?*](https://www.3blue1brown.com/lessons/gpt): the best visual introduction for non-engineers.
- [Stanford CME 295](https://cme295.stanford.edu/syllabus/), lecture 1 slides and video.
- Raschka, *Build a Large Language Model (From Scratch)*, chapter 2 ([code](https://github.com/rasbt/LLMs-from-scratch)): working with text data.

## Suggested pre-work
- First course of the [Hugging Face Fundamentals track on DataCamp](https://www.datacamp.com/tracks/hugging-face-fundamentals).

## Suggested project checkpoint
- Form teams. **Every student creates and verifies a Hugging Face account today**: free deployment of an app in session 10 needs an account that is more than 30 days old (see [Hugging Face and data](../../docs/hugging-face-and-data.md)).
- Optional 5-minute hook: show two menus of project ideas, enterprise use cases and Y Combinator's current [Requests for Startups](https://ycombinator.com/rfs).

## Evaluation habit
Show one hallucination live and ask the class: *how would we measure how often this happens?*

---

[← Overview](../../README.md) · [Session 2 →](../02-how-llms-are-built/README.md)
