# Session 10 · Building and deploying AI applications

*Module 4 · AI Application Engineering: evaluate and ship the solution* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 9](../09-agentic-workflows-and-loops/README.md) · [Overview](../../README.md) · [Session 11 →](../11-evaluation-and-reliability/README.md)

---

- **Why here:** Students need a working, deployed app before they can evaluate it end to end.
- **Trend check:** Deployment, plus **agentic coding as a building tool**. [NYU Stern](https://pages.stern.nyu.edu/~ilobel/Foundations_of_AI_Agents.pdf) Day 3 is "the MBA as a vibecoder", and [CS329Z](https://cs329z.stanford.edu/) L18 covers coding agents.
- **Key topics:**
  - App architecture: UI, backend, model, data and tools.
  - [Gradio](https://www.gradio.app) vs. Streamlit.
  - Deployment on [HF Spaces](https://huggingface.co/docs/hub/spaces-overview) with [ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu), or on [Streamlit Community Cloud](https://streamlit.io/cloud).
  - Secrets and API keys, and cost control.
  - Agentic coding tools (Claude Code, Codex, GitHub Copilot) and **how to review AI-written code**.
- **Hands-on:** Wrap the agent in a Gradio app and deploy it.
- **Teaching sources:**
  - [HF LLM Course, ch. 9 (building and sharing demos)](https://huggingface.co/learn/llm-course/chapter9/1)
  - [HF Spaces docs](https://huggingface.co/docs/hub/spaces-overview)
  - [ZeroGPU docs](https://huggingface.co/docs/hub/spaces-zerogpu)
- ⚠️ **Space limits:** Since mid-2026, free accounts can no longer create Gradio or Docker Spaces on CPU Basic ([forum report](https://discuss.huggingface.co/t/new-free-accounts-cannot-create-cpu-basic-gradio-spaces-only-zerogpu-available/177629)). They can host up to **2 Gradio Spaces on ZeroGPU** only if the account is **verified and older than 30 days**, with **5 GPU minutes per day**. Keep Streamlit Community Cloud as the backup.

### Project checkpoint
Milestone **M5** is due at the end of this week. See the [project guide](../../docs/project.md).

---

[← Session 9](../09-agentic-workflows-and-loops/README.md) · [Overview](../../README.md) · [Session 11 →](../11-evaluation-and-reliability/README.md)
