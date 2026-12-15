# Session 10 · Building and deploying AI applications

*Module 4 · AI Application Engineering: evaluate and ship the solution* · 2 hours

[← Session 9](../09-agentic-workflows-and-loops/README.md) · [Overview](../../README.md) · [Session 11 →](../11-evaluation-in-production/README.md)

---

> **By the end of this session, students can** sketch the architecture of an LLM application, put a simple web interface on their project, publish it for free, estimate its running cost, and use AI coding assistants responsibly to build it.

## Why this session comes here
Teams need a working, shared app before they can evaluate it end to end (session 11) and present it (session 13). Leading courses now also teach **agentic coding**, building with AI coding assistants, which lowers the coding barrier for business students ([NYU Stern](https://pages.stern.nyu.edu/~ilobel/Foundations_of_AI_Agents.pdf) Day 3, "the MBA as a vibecoder"; [CS329Z](https://cs329z.stanford.edu/) L18).

## Key topics

**Architecture of an LLM application**
- The layers: interface, orchestration (workflow or agent), model, knowledge (RAG), tools, logs.
- Drawing your project's architecture on one page.

**Interfaces for prototypes**
- [Gradio](https://www.gradio.app) vs. Streamlit: what each is good at, with the same chat app in both.
- Streaming answers, showing sources, collecting user feedback (thumbs up or down).

**Publishing the app, and what it costs**
- **Hugging Face Spaces:** free accounts can host up to **2 Gradio apps on ZeroGPU**, only if the account is **verified and older than 30 days**, with **5 GPU minutes per day**. Gradio and Docker apps on CPU now require PRO ($9 a month) ([HF docs](https://huggingface.co/docs/hub/spaces-zerogpu), [forum report](https://discuss.huggingface.co/t/new-free-accounts-cannot-create-cpu-basic-gradio-spaces-only-zerogpu-available/177629)).
- **[Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud):** free deployment from a GitHub repository, the course's plan B.
- Secrets and API keys: never in the code or the repository.

**Cost and performance**
- Estimating monthly cost: tokens per request × requests × price.
- Cost levers: smaller models, shorter context, caching, batching.
- Latency and user experience.

**Building with AI coding assistants**
- Agentic coding tools (Claude Code, Codex, GitHub Copilot) and what they are good at.
- **Reviewing AI-written code**: read it, run the tests, never paste secrets, keep changes small.
- Version control basics for business teams: GitHub, commits, README.

**From prototype to production**
- What changes: monitoring, security, access control, scaling, support. Preview of build vs. buy (session 12).

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:40 | Concepts: architecture, interfaces and costs |
| 0:40 to 1:00 | Live demo: build a small Gradio app with a coding assistant, and review its code |
| 1:00 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Project checkpoint briefing |

## Hands-on: [the app template](app/README.md)
Students read, run and change it; no coding from scratch.
1. Start from the [template app](app/README.md): one `answer()` function behind a Gradio and a Streamlit interface, with a request log and thumbs up or down.
2. Plug in the team's own workflow or agent from previous milestones.
3. Publish it on Streamlit Community Cloud (apps that call an API) or on a ZeroGPU Space (apps that run a Hub model).
4. Fill in a one-page cost estimate for 1,000 users a month.

## Data
The team's own project data. Reminder: only **public or synthetic** data goes into a published app.

## Hugging Face, free tier
See the deployment rules above. **The accounts students created in session 1 are what make the free option possible**, because of the 30-day requirement.

## Readings and resources
- [HF LLM Course, chapter 9](https://huggingface.co/learn/llm-course/chapter9/1): building and sharing demos with Gradio.
- [Hugging Face Spaces overview](https://huggingface.co/docs/hub/spaces-overview) and [ZeroGPU docs](https://huggingface.co/docs/hub/spaces-zerogpu).
- [Streamlit Community Cloud docs](https://docs.streamlit.io/deploy/streamlit-community-cloud).

## Suggested project checkpoint
**M5 is due at the end of this week:** a workflow or loop chosen and justified with numbers, and a **deployed app**. See the [project guide](../../docs/project.md).

## Evaluation habit
Add a feedback button to the app and log every request, so session 11 has real data to evaluate.

---

[← Session 9](../09-agentic-workflows-and-loops/README.md) · [Overview](../../README.md) · [Session 11 →](../11-evaluation-in-production/README.md)
