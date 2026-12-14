# Session 11 · Evaluation, observability and reliability

*Module 4 · AI Application Engineering: evaluate and ship the solution* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 10](../10-building-and-deploying-ai-apps/README.md) · [Overview](../../README.md) · [Session 12 →](../12-enterprise-ai-governance/README.md)

---

- **Why here:** It brings together the evaluation habit students have practiced all semester, now applied to a full app.
- **Trend check:** [CS329T](https://web.stanford.edu/class/cs329t/syllabus.html) is a whole course on this. [CS329Z](https://cs329z.stanford.edu/) gives it three to four lectures, and [CME 295](https://cme295.stanford.edu/syllabus/) L8 and CS224N Assignment 4 also cover it. **MSBA students have a real advantage here.**
- **Key topics:**
  - Evaluation datasets and golden sets.
  - **Metrics by layer:**

    | Layer | What to measure |
    |---|---|
    | Structured outputs | Schema compliance, extraction accuracy |
    | RAG | Retrieval quality, faithfulness, answer relevance |
    | Tool calling | Tool selection, argument correctness |
    | Agents | Task completion, execution trajectory |
    | Business app | Reliability, cost, latency, business value |

  - LLM-as-judge and its biases.
  - Tracing with OpenTelemetry, and regression testing.
  - Adversarial testing.
  - **Statistics:** confidence intervals and how to compare two systems.
- **Hands-on:** Build a test harness, run an LLM judge and red-team your own app.
- **Teaching sources:**
  - [CS329T syllabus](https://web.stanford.edu/class/cs329t/syllabus.html)
  - [CME 295](https://cme295.stanford.edu/syllabus/) L8
  - [HF Agents Course Bonus Unit 2: observability and evaluation](https://huggingface.co/learn/agents-course/bonus-unit2/introduction)
- **Pre-work:** [DeepLearning.AI: Evaluating AI Agents](https://www.deeplearning.ai/short-courses/evaluating-ai-agents/) (Arize, 2 h 41 min).

---

[← Session 10](../10-building-and-deploying-ai-apps/README.md) · [Overview](../../README.md) · [Session 12 →](../12-enterprise-ai-governance/README.md)
