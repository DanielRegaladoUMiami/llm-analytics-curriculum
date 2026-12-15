[← Back to overview](../README.md)

# Is each session worth it? The evidence

Benchmark syllabi show what universities teach. This section checks what **industry actually uses and hires for**, so that every session earns its 2 hours.

### What the data says (2025 and 2026)

| Finding | Number | Source |
|---|---|---|
| Agents are mainstream | **74%** of AI builders use agents to run workflows; 32% use several agents together | [Menlo Ventures, Nov 2026](https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf) |
| ...but few are scaled | **40%** of large enterprises scale agents (up from 27%); about **2 in 10** organizations overall | [McKinsey State of AI, Aug 2026](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) |
| ...and many will fail | **Over 40%** of agentic AI projects will be canceled by end of 2027, due to cost, unclear value or weak risk controls | [Gartner, Jun 2025](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027) |
| Production agents are simple | **80%** of case studies use predefined workflows; **68%** of agents run fewer than 10 steps before a human steps in; **85%** are custom code on direct API calls | [Measuring Agents in Production](https://arxiv.org/html/2512.04123v3) |
| Fine-tuning is niche but growing | **70%** of production cases use off-the-shelf models with no fine-tuning; **10%** of builders post-train (up from 6%) | [Measuring Agents](https://arxiv.org/html/2512.04123v3); [Menlo](https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf) |
| Open models are gaining usage | Open-source share of tokens rose from **11% to 19%** in a year | [Menlo](https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf) |
| Prompting is still manual craft | **79%** write prompts by hand; only **9%** use optimizers like DSPy | [Measuring Agents](https://arxiv.org/html/2512.04123v3) |
| Evaluation is the gap | **87%** run evals and **70%** use LLM-as-judge, but only **12%** are very confident they would catch a quality regression | [LangChain State of Agent Engineering, Dec 2026](https://langchain.com/state-of-agent-engineering) |
| Security is the top blocker | **33%** name security and compliance as the main barrier to production (up from 16%) | [LangChain](https://langchain.com/state-of-agent-engineering) |
| Coding agents are the biggest market | Coding is the largest AI app category (**$34B**); **32%** of organizations skipped buying software because they could build it with agentic coding | [Menlo](https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf); [McKinsey](https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai) |
| The provider market moves fast | Enterprise API spend: Anthropic **55%**, OpenAI **31%**, Google **9%** (a year earlier: 40%, 27%, 21%) | [Menlo](https://menlovc.com/wp-content/uploads/2026/11/menlo_ventures_enterprise_ai_report-2026-110326.pdf) |
| MCP is the standard | **97M** monthly SDK downloads and **10,000** active servers; supported by ChatGPT, Claude, Gemini, Microsoft Copilot and VS Code | [MCP blog, Dec 2025](https://blog.modelcontextprotocol.io/posts/2025-12-09-mcp-joins-agentic-ai-foundation/) |
| Copilot is where many students will work | **30M+** paid Microsoft 365 Copilot seats | [Microsoft, Jul 2026](https://www.microsoft.com/en-us/microsoft-365/blog/2026/07/30/the-next-measure-of-ai-momentum-is-work-transformed/) |
| The jobs are there | Postings for agentic AI skills grew **280%** to about **90,000** in 2025, with a median salary of **$153K**; Python is the most requested skill | [Lightcast](https://lightcast.io/blog/tracking-the-agentic-ai-explosion-in-jobs); [Lightcast on AI Index 2026](https://lightcast.io/resources/blog/stanford-ai-2026) |

### Verdict per session

**Rating:** ⭐⭐⭐ must teach · ⭐⭐ worth it, keep it tight · ⭐ compress or make optional

| # | Session | Worth it? | Why, based on the evidence | What it means for the session |
|---|---|---|---|---|
| 1 | Intro to LLMs | ⭐⭐⭐ | Every course opens this way | Short theory and launch the project on day 1 |
| 2 | How LLMs are built: transformer, training, reasoning | ⭐⭐ | Practitioners rarely build models (85% build on direct API calls) and only 10% post-train, but every benchmark teaches the architecture, every frontier model is now a reasoning model, and it is **the course's differentiator** among business schools | Two former sessions joined into one, intuition first, plus HW1. **It should not grow** |
| 3 | APIs & structured outputs | ⭐⭐⭐ | Provider share changed sharply in one year; 59% of deployed agents coordinate several models | Code that works with any provider; structured outputs as the bridge to analytics |
| 4 | Evaluation foundations | ⭐⭐⭐ | 87% run evals but only 12% are very confident they would catch a regression; MSBA students already have the statistics | Taught in week 2 so that every later session is measured with a method, not by impression |
| 5 | Prompt & context engineering | ⭐⭐⭐ | 79% of teams still write prompts by hand | Teach the craft plus testing; skip prompt optimizers |
| 6 | RAG | ⭐⭐ | Enterprise chatbots are the #2 spend category ($25B); 69% of production agents read confidential data | One modern session, not the center of the course |
| 7 | Tool calling, agent loop & MCP | ⭐⭐⭐ | Agents are mainstream and MCP is the standard | Build from scratch, then MCP |
| 8 | Agent harness engineering | ⭐⭐⭐ | Reliability comes from simple, controllable design; security is handled by design (read-only access) | Frame the harness as **reliability engineering** |
| 9 | Workflows & loops | ⭐⭐⭐ for workflows, ⭐ for the "loop engineering" label | 80% use predefined workflows; Gartner expects 40%+ of agent projects to be canceled | Center it on **workflow vs. agent**; keep multi-agent brief |
| 10 | Build, deploy & agentic coding | ⭐⭐⭐ | Coding agents are the largest market, and companies now build instead of buying | Include agentic coding as a building skill |
| 11 | Evaluating apps and agents | ⭐⭐⭐ **(top)** | 70% use LLM-as-judge, and judges need calibration; almost everyone runs evals, but almost no one trusts them | Judges, agent trajectories and monitoring, building on session 4 |
| 12 | Enterprise, security & Copilot | ⭐⭐⭐ | Security is the #1 blocker; 30M+ Copilot seats; Gartner's cancellation reasons are cost, value and risk | More time on security; a 45 minute Copilot demo |

**Bottom line:** no topic was cut. The two theory sessions with the weakest practical evidence were joined into one (session 2), which stays because it is the course's differentiator and matches the course's emphasis on concepts, but **it should not grow**. The session this freed went to the topic with the strongest evidence: evaluation is now taught twice, its foundations in week 2 (session 4) and full systems in week 6 (session 11). If more time is needed, take it from session 2 and give it to security (12).

> **Caveat:** These are industry surveys, mostly of builders and large companies, and some come from vendors (LangChain, Menlo). They show direction, not precise truth.
