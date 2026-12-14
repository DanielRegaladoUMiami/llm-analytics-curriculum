# Session 4 · LLM APIs, the model ecosystem and structured outputs

*Module 2 · Working with LLMs: engineer the inputs and outputs* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 3](../03-training-post-training-reasoning/README.md) · [Overview](../../README.md) · [Session 5 →](../05-prompt-and-context-engineering/README.md)

---

- **Why here:** This is the bridge from the model to the system. Structured outputs turn LLM text into **data**, which is the strongest link to analytics skills.
- **Trend check:** Code that works with any provider, mixing open and closed models and running some locally.
- **Key topics:**
  - Hosted APIs vs. open models ([HF Inference Providers](https://huggingface.co/docs/inference-providers/index), [Ollama](https://ollama.com)).
  - Model selection by quality, cost, latency and privacy.
  - Streaming and multimodal inputs.
  - **Structured outputs** with JSON schema and [Pydantic](https://docs.pydantic.dev), with validation and retries.
- **Hands-on:**
  - Run the same task on two hosted providers and one local model.
  - Extract fields from customer reviews into a Pydantic schema, then into a dataframe.
- **Teaching sources:**
  - [OpenAI structured outputs guide](https://platform.openai.com/docs/guides/structured-outputs)
  - [Claude Developer Platform](https://platform.claude.com)
  - [HF Inference Providers](https://huggingface.co/docs/inference-providers/index)
  - [Ollama](https://ollama.com)
- **Pre-work:** [DeepLearning.AI: Function-calling and data extraction with LLMs](https://www.deeplearning.ai/short-courses/function-calling-and-data-extraction-with-llms/) (about 1 h).
- **Evaluation habit:** Schema compliance rate and field accuracy on a **20 example test set** that every team keeps all semester.
- 💰 **Note:** HF Inference Providers is pay-as-you-go for free accounts. Monthly credits are included only for PRO and Team plans. Plan an API budget (see [logistics](../../docs/logistics.md)).

### Project checkpoint
Milestone **M2** is due at the end of this week. See the [project guide](../../docs/project.md).

---

[← Session 3](../03-training-post-training-reasoning/README.md) · [Overview](../../README.md) · [Session 5 →](../05-prompt-and-context-engineering/README.md)
