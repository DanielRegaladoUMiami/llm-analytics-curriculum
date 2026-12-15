# Session 3 · LLM APIs, the model ecosystem and structured outputs

*Module 2 · Working with LLMs: engineer and measure the inputs and outputs* · 2 hours

[← Session 2](../02-how-llms-are-built/README.md) · [Overview](../../README.md) · [Session 4 →](../04-evaluation-foundations/README.md)

---

> **By the end of this session, students can** call an LLM from Python, choose a model on quality, cost, speed and privacy, and turn unstructured text into a clean table they can analyze.

## Why this session comes here
It is the bridge from the model to the system. **Structured outputs turn LLM text into data**, which is where business analytics students have the biggest advantage: once the output is a dataframe, everything they know (pandas, SQL, dashboards, statistics) applies. It also sets up session 4: once the output is a table, it can be measured.

## Key topics

**Calling a model**
- What an API call looks like: messages (system, user, assistant) and settings (temperature, maximum length).
- Tokens in, tokens out: estimating the **cost per task** and per month at business volume.
- Latency, streaming and rate limits; batch processing for large jobs.

**Choosing a model**
- Closed (API) vs. open-weight (local) models; small vs. large; reasoning vs. standard.
- The four-way trade-off: quality, cost, speed and data privacy.
- Reading a model card, and what open-weight licenses allow commercially.
- Running an open model locally with [Ollama](https://docs.ollama.com/API/openai-compatibility) when data cannot leave the company.
- Writing code that works with any provider, so switching models is a one-line change.

**Structured outputs**
- Why free text is hard to use downstream.
- Defining the output you want as a schema with [Pydantic](https://docs.pydantic.dev): fields, types, allowed values.
- Validation and retries when the model gets it wrong.
- Classic analytics uses: tagging tickets, coding survey answers, extracting fields from emails, invoices or contracts.

**Beyond text**
- Multimodal inputs in one slide: reading a receipt, a chart or a scanned form.

**Data and compliance**
- What not to send to an external API (personal and confidential data), and how to check a provider's data terms.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:50 | Concepts: calling and choosing models |
| 0:50 to 1:10 | Concepts: structured outputs |
| 1:10 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Preview of session 4: how good is this extraction, really? |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/03-apis-and-structured-outputs/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Send the same request to one hosted model and one local model (Ollama). Compare answer, speed and cost. Optionally, add a reasoning model on a business math problem and compare its accuracy, length and cost.
2. Define a Pydantic schema for customer support messages: `category`, `intent`, `sentiment`, `urgency`.
3. Extract those fields from 200 messages into a dataframe.
4. Take a **first look at accuracy** against the dataset's real `category` and `intent` labels. Session 4 turns this into a proper evaluation, with the same data.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [bitext customer support dataset](https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset) | 26,872 customer messages with **true category and intent labels** (orders, refunds, invoices, delivery...), so extraction accuracy can be measured | CDLA-Sharing-1.0 |

## Hugging Face, free tier
Downloading the dataset and open models is free. **Hugging Face Inference Providers is not free**: free accounts get no monthly credits and must buy them (PRO accounts get $2 a month). The course therefore uses **one hosted provider paid by the course budget, plus free local models with Ollama**. See [Hugging Face and data](../../docs/hugging-face-and-data.md).

## Readings and resources
- [OpenAI: structured outputs guide](https://developers.openai.com/api/docs/guides/structured-outputs).
- [Pydantic documentation](https://docs.pydantic.dev).
- [Ollama: OpenAI-compatible API](https://docs.ollama.com/API/openai-compatibility): the same code talks to a local model.
- [HF LLM Course, chapter 2](https://huggingface.co/learn/llm-course/chapter2/1): using models from the Hub.

## Suggested pre-work
- [DeepLearning.AI: Function-calling and data extraction with LLMs](https://www.deeplearning.ai/short-courses/function-calling-and-data-extraction-with-llms/) (about 1 h 20 min).

## Suggested project checkpoint
**Start M2** (due at the end of this week, after session 4): run a baseline on the team's own data and draft the structured output schema. See the [project guide](../../docs/project.md).

## Evaluation habit
Schema compliance rate and field accuracy on 200 messages. Session 4 asks the next question: *how sure are we about those numbers, and is the cheaper model good enough?*

---

[← Session 2](../02-how-llms-are-built/README.md) · [Overview](../../README.md) · [Session 4 →](../04-evaluation-foundations/README.md)
