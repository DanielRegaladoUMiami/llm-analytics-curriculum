[← Back to overview](../README.md)

# Design decisions

Many LLM courses designed in 2023 and 2024 follow a similar outline: an introduction, a lecture on APIs, prompt engineering, attention, training, RAG, fine-tuning, building an app, evaluation and ethics. That outline is a good base, but by 2026 the field and the leading courses have moved. This page explains what this curriculum changes, in what order, and why.

## What the 2026 benchmarks show

Across the courses reviewed in [benchmarks](benchmarks.md) (Stanford CME 295, CS224N, CS329T, CS329Z, Berkeley Agentic AI, NYU Stern) three shifts stand out:

1. **RAG is no longer the center of an LLM course.** It is taught as one way to fill the model's context with company documents. CME 295 covers RAG, tool calling, MCP and harnesses in a single agents lecture; this curriculum gives it one session of twelve.
2. **Students build things by hand before using a framework.** CS329Z builds RAG, tool use and the agent loop from scratch before teaching DSPy and LangGraph.
3. **Evaluation is a recurring habit, not a single lecture.** CS329Z gives it three to four lectures, and CS329T is built around it.

## Why this order

**The rule:** each session uses what the one before it built, and nothing is changed before it can be measured.

| # | Session | Needs from before | Gives to what comes next |
|---|---|---|---|
| 1 | Introduction to LLMs | Python, statistics, introductory machine learning | A shared vocabulary: tokens, embeddings, context window, sampling |
| 2 | How LLMs are built | The vocabulary from session 1 | A mental model of how the model works, and the **decision ladder** |
| 3 | APIs and structured outputs | Knowing what a model is and what it costs | LLM output as a table: the first **baseline** |
| 4 | Evaluation foundations | A baseline to measure | The test set, metrics, confidence intervals and **scorecard** used by every later session |
| 5 | Prompt and context engineering | A way to tell if one prompt beats another | Better context, and the first measured improvement |
| 6 | RAG | Context engineering (retrieval fills the context) | Knowledge from documents, measured with recall@k |
| 7 | Tools, agent loop and MCP | Structured outputs (tool arguments are schemas) and context | An agent in plain Python |
| 8 | Agent harness | The bare agent | A reliable agent: state, guardrails, retries and tracing |
| 9 | Workflows and loops | Agents and the harness | The choice between workflow, agent and loop, made on accuracy per dollar |
| 10 | Build and deploy | A working system | A deployed app that logs every request |
| 11 | Evaluating apps and agents | A deployed app and its traces | LLM judges, agent evaluation and monitoring |
| 12 | Enterprise AI | Knowing what can go wrong | Security, governance and build vs. buy |

Three choices about the order deserve an explanation.

**1. Foundations take two sessions, not three.** The architecture and training are joined in session 2, taught with intuition and visuals. The theory order follows CME 295 (architecture, then training, then reasoning), but compressed: in industry, 85% of production agents are custom code on direct API calls, 70% use models with no fine-tuning, and only 10% of builders post-train (see [evidence](evidence.md)). Business analytics students need to understand the model well enough to make good decisions, not to build one. Students who want more can follow Karpathy or Raschka, and homework 1 gives everyone hands-on time with a small GPT and with fine-tuning.

**2. Evaluation comes in week 2, right after the first LLM calls.** Every session from 5 to 9 asks students to compare a new version with the old one on their test set. If evaluation were taught at the end, five weeks of "is it better?" would be answered by impression. Teaching the foundations in session 4 gives the weekly habit a method: dev and test sets, the right metric, confidence intervals and error analysis. It also fits the project: M2 (end of week 2) becomes the baseline, test set and scorecard that every later milestone reuses. Industry shows why this matters: 87% of teams run evaluations, but only 12% are very confident they would catch a drop in quality.

**3. Evaluation returns in week 6, for what only makes sense at the end.** LLM judges for open-ended answers, agent trajectories, observability and monitoring after launch need a complete, deployed system. So evaluation is taught twice, which matches the benchmarks: CS329Z gives evaluation three to four lectures, and CS329T is built around it.

## The nine decisions

| # | Decision | Instead of | Why |
|---|---|---|---|
| 1 | **Theory first, in one session.** The transformer, training, post-training and reasoning are joined in session 2, intuition first | Teaching APIs before the architecture, or spending two or three sessions on theory | Students should see the model before an API hides it, but business students need the mental model, not the math. Pretraining, post-training and adaptation are one story. |
| 2 | **Evaluation is taught twice:** foundations in session 4, full systems in session 11 | One evaluation lecture near the end | Every later session is measured, so the method must come first. Judges, agents and monitoring need a finished app. See [why this order](#why-this-order). |
| 3 | **Prompt engineering becomes prompt *and context* engineering** | Prompt tips | The useful skill is building, in code, the instructions, data, memory and tool results that a model receives ([Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)). |
| 4 | **RAG stays, modernized, as one session** | RAG as the backbone | It covers hybrid search, reranking, agentic RAG and *when long context is enough*. |
| 5 | **Three agent sessions**: tools and MCP, harness, workflows and loops | One agents lecture, or none | Agents are mainstream in industry, but most production agents are simple, structured workflows (see [evidence](evidence.md)). |
| 6 | **MCP is taught together with tool calling** (session 7), at an introductory level | MCP squeezed into the app-building session | One 2-hour session cannot cover MCP, integration and an app. Deeper MCP belongs in a follow-on agentic analytics course. |
| 7 | **Hands-on fine-tuning goes to homework** | A full fine-tuning lecture | Most production teams use off-the-shelf models; the concept and a decision rule matter more than class time on training. |
| 8 | **"Loop engineering" is taught as feedback loops, with a caveat** | Building a lecture around a new label | The term is spreading, but the only empirical study ([Lulla et al., 2026](https://arxiv.org/abs/2608.21884)) is about coding agents and finds no systematic evidence of benefits yet. |
| 9 | **One tool per job, code that works with any provider** | 13+ tools, one vendor as the default | Enterprise API spend shifted a lot in a single year. A 6-week course cannot afford setup time on many frameworks. |

## Two more choices

- **Low code is a 45-minute demo, not a module.** Many companies only allow Microsoft Copilot Studio, so students should see that the same four pieces (instructions, knowledge, tools, orchestration) exist there. One demo is enough once the concepts are clear.
- **Agentic coding is part of building apps.** Coding agents are the largest AI application market, and leading courses now teach how to build with them and how to review what they write.

## What is deliberately left out

Statistical and forecasting agents, enterprise data integration in depth and analytical validation belong to a follow-on agentic analytics course. Keeping them out lets this course focus on the LLM itself and the system around it.
