# Large Language Models for Business Analytics
### A suggested 12-session graduate curriculum

> **What this is.** A suggested design for a hypothetical graduate course on large language models for business analytics students. It is a proposal, not an official syllabus. It includes a session-by-session plan with linked material, the industry evidence behind each choice, a running project and one runnable sample lab.

---

## At a glance

| Item | Detail |
|---|---|
| **Format** | 12 sessions of 2 hours, 2 per week over 6 weeks, plus a final presentation session |
| **Audience** | **Business school** students in a master's in business analytics, **not** computer science or engineering. They know Python (pandas), statistics and introductory machine learning; no deep learning background is assumed |
| **Backbone** | Three skills that outlast any tool: **understand the model → engineer the system → evaluate the solution** |
| **Running theme** | LLM → LLM with structured outputs → with retrieval → with tools → agent → agentic workflow |
| **Reference case** | *Acme Outdoor*, a fictional retailer used in every in-class demo. Students apply each session to **their own project** |
| **Principles** | Concepts over tools · intuition and visuals before math · notebooks students read, run and change (no coding from scratch) · business data in every session · evaluation every week · free tools first |
| **Cost** | Only the **free tier** of Hugging Face, free Colab or laptops, and one hosted LLM provider paid from the course budget. See [what is free](docs/hugging-face-and-data.md) |

## Schedule

**Prep effort:** 🟢 reuse common material · 🟡 update · 🔴 new preparation

| Week | # | Session | Module | Prep | Suggested project checkpoint |
|---|---|---|---|---|---|
| 1 | 1 | [Introduction to LLMs and the ecosystem](sessions/01-intro-to-llms/README.md) | 1 · Foundations | 🟢 | |
| 1 | 2 | [Attention and the Transformer](sessions/02-attention-and-transformers/README.md) | 1 · Foundations | 🟢 | **M1** proposal + dataset on HF Hub |
| 2 | 3 | [Training, post-training and reasoning](sessions/03-training-post-training-reasoning/README.md) | 1 · Foundations | 🟡 | |
| 2 | 4 | [LLM APIs, model ecosystem and structured outputs](sessions/04-apis-and-structured-outputs/README.md) | 2 · Working with LLMs | 🟡 | **M2** baseline + test set · HW1 due |
| 3 | 5 | [Prompt and context engineering](sessions/05-prompt-and-context-engineering/README.md) | 2 · Working with LLMs | 🟡 | |
| 3 | 6 | [Retrieval-augmented generation](sessions/06-retrieval-augmented-generation/README.md) | 2 · Working with LLMs | 🟢 | **M3** context + RAG |
| 4 | 7 | [Tool calling, the agent loop and MCP](sessions/07-tool-calling-agent-loop-mcp/README.md) · [sample lab](labs/session-07-agent-from-scratch/README.md) | 3 · Agent Engineering | 🔴 | |
| 4 | 8 | [Agent harness engineering](sessions/08-agent-harness-engineering/README.md) | 3 · Agent Engineering | 🔴 | **M4** agent with tools + harness |
| 5 | 9 | [Agentic workflows and loop engineering](sessions/09-agentic-workflows-and-loops/README.md) | 3 · Agent Engineering | 🔴 | |
| 5 | 10 | [Building and deploying AI applications](sessions/10-building-and-deploying-ai-apps/README.md) | 4 · Application Engineering | 🟡 | **M5** workflow + deployed app |
| 6 | 11 | [Evaluation, observability and reliability](sessions/11-evaluation-and-reliability/README.md) | 4 · Application Engineering | 🟡 | |
| 6 | 12 | [Enterprise AI: governance, security and low code](sessions/12-enterprise-ai-governance/README.md) | 4 · Application Engineering | 🟡 | **M6** evaluation report + governance note |
| 7 | 13 | [Final project presentations](sessions/13-final-presentations/README.md) | | | Final |

## Repository map

```
.
├── README.md                     ← you are here
├── docs/
│   ├── design-decisions.md       why this order and these topics
│   ├── hugging-face-and-data.md  what is free, and the dataset used in each session
│   ├── evidence.md               industry data and a worth-it rating per session
│   ├── project.md                running project and weekly milestones
│   ├── tool-stack.md             one tool per job
│   ├── grading.md                suggested assessment
│   ├── logistics.md              checklist before the semester
│   └── benchmarks.md             comparable courses (Stanford, Berkeley, NYU Stern, HF...)
├── sessions/
│   ├── 01-intro-to-llms/ … 13-final-presentations/
│   │   └── README.md             topics, hands-on, sources, pre-work, milestone
├── labs/
│   └── session-07-agent-from-scratch/   runnable sample lab (agent + MCP, offline mock mode)
└── project/
    ├── proposal-template.md
    └── milestone-template.md
```

## Where to start

- **If you are reviewing the design:** read [design decisions](docs/design-decisions.md), then [evidence](docs/evidence.md).
- **If you are preparing a session:** open its folder under [`sessions/`](sessions/). Each one lists learning objectives, key topics, a suggested in-class plan, data, free-tier notes, resources, and the suggested homework or project checkpoint. Every link has been checked.
- **If you are budgeting the course:** read [Hugging Face and data](docs/hugging-face-and-data.md).
- **If you want to see what a lab feels like:** run the [session 7 sample lab](labs/session-07-agent-from-scratch/README.md). It works offline in mock mode.

## Status

| Part | Status |
|---|---|
| Curriculum, evidence, project, stack, logistics | ✅ Draft ready for review |
| Session 7 lab (agent from scratch + MCP) | ✅ Runnable sample |
| Suggested notebooks for the other sessions | ⏳ To build once the structure is approved (datasets already chosen) |
| Reference implementation (Acme Outdoor) | ⏳ To build |

---

*Links checked December 2026. Free tiers, versions and prices change quickly, so re-check [tool-stack](docs/tool-stack.md) and [logistics](docs/logistics.md) before the semester.*

## License

This repository uses two licenses:

- **Course content** (this README, [`sessions/`](sessions/), [`docs/`](docs/) and [`project/`](project/)) is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [LICENSE](LICENSE). You may reuse and adapt it, including commercially, as long as you give credit and link back to this repository.
- **Code** and everything else in [`labs/`](labs/) is licensed under the [MIT License](https://opensource.org/licenses/MIT). See [labs/LICENSE](labs/LICENSE). You may use it in any project, as long as you keep the copyright notice.
