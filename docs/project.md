[← Back to overview](../README.md)

# Suggested running project

*Everything on this page is a suggestion the instructor can adapt.*

**The idea:** Each team (suggested 2 to 3 students) builds an AI application for a business problem of their choice. Every week they apply the two sessions they just covered. The instructor demos each step on **Acme Outdoor**, which gives the instructor one reference implementation to teach and debug from.

**Rules**

- **Data:** The proposal must include **documents** (for RAG) and **tabular data** (for tools). Data must be **public or synthetic**, never confidential employer data, because it will go to the HF Hub and external APIs. See the [data rules](hugging-face-and-data.md#4-rules-for-the-teams-own-project-data).
- **Format:** Each milestone is a one-page PDF plus a repository link, the same format NYU Stern uses.
- **Sessions 1 and 2 do not apply to the project.** Suggested homework 1 (a guided small-GPT notebook, plus prompting vs. fine-tuning) is common to everyone.
- **One test set all semester.** From M2 on, every milestone reports its numbers on the same dev and test sets, with confidence intervals (method from [session 4](../sessions/04-evaluation-foundations/README.md)). The test set can grow, but it is never used to tune prompts.
- **No coding from scratch.** Teams adapt the in-class notebooks to their own data, and may use AI coding assistants (session 10) as long as they can explain every part of their code.

| Suggested checkpoint | Due | Deliverable | Free tool piece |
|---|---|---|---|
| **M1** | End of week 1 | Problem, users, value proposition, data sources | **Upload the dataset to the HF Hub** ([guide](https://huggingface.co/docs/hub/datasets-adding)) |
| **M2** | End of week 2 | Baseline: a Hub model vs. an API model, a structured output schema, a dev set and a test set (at least 20 test examples to start), and the first **scorecard** with confidence intervals | **Load a model from the Hub** |
| **M3** | End of week 3 | Context engineering + RAG over their documents, with recall@k | Embeddings model from the Hub |
| **M4** | End of week 4 | An agent with tools over their data, an MCP server and a harness (state, guardrails, tracing) | |
| **M5** | End of week 5 | A workflow or loop chosen and justified, and a **deployed app** | Publish with the [app template](../sessions/10-building-and-deploying-ai-apps/app/README.md): Streamlit Community Cloud, or a **ZeroGPU Space** if the app runs a Hub model (account must be 30+ days old) |
| **M6** | End of week 6 | Evaluation report (one metric per layer, an LLM judge checked against human labels if needed, a monitoring plan), red-team results and a governance note | |
| **Final** | Session 13 | Live demo and presentation | |

**What graders check in the final project**:

- A clear business problem and value proposition.
- **An architecture that fits the problem.** Multi-agent is *not* required, and a well-justified simple design scores well.
- Integration with external data, knowledge or tools.
- A systematic evaluation.
- Cost, reliability, security and limitations.
- A working interface.

Templates: [proposal](../project/proposal-template.md) · [weekly milestone](../project/milestone-template.md)
