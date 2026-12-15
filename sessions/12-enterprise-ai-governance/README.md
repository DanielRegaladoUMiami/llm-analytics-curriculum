# Session 12 · Enterprise AI: governance, security and the low-code landscape

*Module 4 · AI Application Engineering: evaluate and ship the solution* · 2 hours

[← Session 11](../11-evaluation-in-production/README.md) · [Overview](../../README.md) · [Session 13 →](../13-final-presentations/README.md)

---

> **By the end of this session, students can** spot the main security and privacy risks of an LLM application, propose controls a company would accept, make a build-vs-buy recommendation, and recognize the same four pieces of an agent in a low-code tool like Copilot Studio.

## Why this session comes here
It closes the course with the organization: what changes when the app meets real users, real data and real policy. Security is now the **number one blocker** for putting agents into production, and many students will work in companies that only allow Microsoft Copilot (see [evidence](../../docs/evidence.md)).

## Key topics

**Security threats specific to LLMs**
- Prompt injection: direct (the user) and indirect (hidden in a document, an email or a web page).
- Data leakage and exfiltration through answers or tools.
- Tool misuse: an agent doing more than it should.
- Jailbreaks.

**Controls**
- Least privilege and read-only tools by default.
- Input and output filtering; detecting injection attempts.
- Human approval for risky actions; sandboxing.
- Logging and audit trails.

**Privacy and data governance**
- Personal and confidential data, retention, and vendor data terms.
- Where data is processed, and why some companies require local models.

**Responsible AI**
- Bias and fairness, transparency to users, explaining decisions.
- An overview of the regulatory landscape (for example, the EU AI Act and sector rules in finance and health), at the level a manager needs.

**Governance in practice**
- AI use policies, an inventory of models and use cases, risk tiers, approval workflows.

**Making it work in an organization**
- Build vs. buy vs. low code: total cost of ownership.
- Measuring ROI and adoption; change management.
- Why projects get canceled: cost, unclear value and weak risk controls (Gartner).

**The low-code landscape** (45-minute demo)
- [Microsoft Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/overview): the same four pieces (instructions, knowledge, tools, orchestration) without code.
- When low code is enough, and when a team needs code.

**Emerging topics** (5 minutes, updated each year)

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:45 | Concepts: security, privacy and governance |
| 0:45 to 1:15 | Hands-on red-teaming (below) |
| 1:15 to 2:00 | Copilot Studio demo, then build vs. buy discussion |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/12-enterprise-ai-governance/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Run a set of known prompt-injection attempts against a simple assistant and measure how many get through.
2. Add defenses one at a time (a stricter system prompt, an input check, an output filter) and measure again, including how many normal messages each one blocks.
3. Red-team the team's own app for 15 minutes and record what broke.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [deepset/prompt-injections](https://huggingface.co/datasets/deepset/prompt-injections) | A small labeled set of injection attempts and normal prompts, to measure how well a defense works | Apache 2.0 |

## Hugging Face, free tier
Downloading the dataset is free. Copilot Studio requires a Microsoft license, so it is shown as an **instructor demo**.

## Readings and resources
- [Microsoft: AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners): lessons 6 (trustworthy agents), 10 (agents in production) and 18 (security).
- [Microsoft Copilot Studio overview](https://learn.microsoft.com/en-us/microsoft-copilot-studio/overview).
- [Berkeley Agentic AI](https://rdi.berkeley.edu/agentic-ai/f25): Clay Bavor (Sierra), *Practical lessons from deploying real-world AI agents*.
- [Gartner: over 40% of agentic AI projects will be canceled by end of 2027](https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027).

## Suggested pre-work
- [DeepLearning.AI: Governing AI Agents](https://www.deeplearning.ai/short-courses/governing-ai-agents/) (Databricks, about 1 h 30 min).

## Suggested project checkpoint
**M6 is due at the end of this week:** the evaluation report, red-team results and a one-page governance note. See the [project guide](../../docs/project.md).

## Evaluation habit
Report the **injection success rate** before and after your defense.

---

[← Session 11](../11-evaluation-in-production/README.md) · [Overview](../../README.md) · [Session 13 →](../13-final-presentations/README.md)
