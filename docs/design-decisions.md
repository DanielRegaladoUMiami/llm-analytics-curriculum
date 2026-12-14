[← Back to overview](../README.md)

# Design decisions

Many LLM courses designed in 2023 and 2024 follow a similar outline: an introduction, a lecture on APIs, prompt engineering, attention, training, RAG, fine-tuning, building an app, evaluation and ethics. That outline is a good base, but by 2026 the field and the leading courses have moved. This page explains what this curriculum changes and why.

## What the 2026 benchmarks show

Across the courses reviewed in [benchmarks](benchmarks.md) (Stanford CME 295, CS224N, CS329T, CS329Z, Berkeley Agentic AI, NYU Stern) three shifts stand out:

1. **RAG is now one part of context engineering**, not the center of the course. CME 295 covers RAG, tool calling, MCP and harnesses in a single agents lecture.
2. **Students build things by hand before using a framework.** CS329Z builds RAG, tool use and the agent loop from scratch before teaching DSPy and LangGraph.
3. **Evaluation is a recurring habit, not a single lecture.** CS329Z gives it three to four lectures, and CS329T is built around it.

## The eight decisions

| # | Decision | Instead of | Why |
|---|---|---|---|
| 1 | **Theory first, then systems.** Attention is session 2, and training, post-training and reasoning are joined in session 3 | Teaching APIs and prompting before the architecture, and splitting training from fine-tuning | Students should see the architecture before an API hides it. Pretraining, post-training and adaptation are one story. |
| 2 | **Prompt engineering becomes prompt *and context* engineering** | Prompt tips | The useful skill is building, in code, the instructions, data, memory and tool results that a model receives ([Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). |
| 3 | **RAG stays, modernized, as one session** | RAG as the backbone | It covers hybrid search, reranking, agentic RAG and *when long context is enough*. |
| 4 | **Three agent sessions**: tools and MCP, harness, workflows and loops | One agents lecture, or none | Agents are mainstream in industry, but most production agents are simple, structured workflows (see [evidence](evidence.md)). |
| 5 | **MCP is taught together with tool calling** (session 7), at an introductory level | MCP squeezed into the app-building session | One 2-hour session cannot cover MCP, integration and an app. Deeper MCP belongs in a follow-on agentic analytics course. |
| 6 | **Hands-on fine-tuning goes to homework** | A full fine-tuning lecture | Most production teams use off-the-shelf models; the concept and a decision rule matter more than class time on training. |
| 7 | **"Loop engineering" is taught as feedback loops, with a caveat** | Building a lecture around a new label | The term is spreading, but the only empirical study ([Lulla et al., 2026](https://arxiv.org/abs/2608.21884)) is about coding agents and finds no systematic evidence of benefits yet. |
| 8 | **One tool per job, code that works with any provider** | 13+ tools, one vendor as the default | Enterprise API spend shifted a lot in a single year. A 6-week course cannot afford setup time on many frameworks. |

## Two more choices

- **Low code is a 45-minute demo, not a module.** Many companies only allow Microsoft Copilot Studio, so students should see that the same four pieces (instructions, knowledge, tools, orchestration) exist there. One demo is enough once the concepts are clear.
- **Agentic coding is part of building apps.** Coding agents are the largest AI application market, and leading courses now teach how to build with them and how to review what they write.

## What is deliberately left out

Statistical and forecasting agents, enterprise data integration in depth and analytical validation belong to a follow-on agentic analytics course. Keeping them out lets this course focus on the LLM itself and the system around it.
