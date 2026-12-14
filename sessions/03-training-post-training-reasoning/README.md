# Session 3 · Training, post-training and reasoning

*Module 1 · LLM Foundations: understand the model* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 2](../02-attention-and-transformers/README.md) · [Overview](../../README.md) · [Session 4 →](../04-apis-and-structured-outputs/README.md)

---

- **Why here:** It closes "understand the model": how a model learns, how it becomes an assistant, and why reasoning models behave differently.
- **Trend check:** The emphasis moved from fine-tuning to post-training and reasoning RL. [CME 295](https://cme295.stanford.edu/syllabus/) L3 and L4 cover SFT, LoRA, RLHF/DPO and GRPO/RLVR. [CS224N W26](https://web.stanford.edu/class/cs224n/) has a post-training lecture and two reasoning lectures.
- **Key topics:**
  - Pretraining and next-token loss, with a brief look at scaling laws.
  - SFT and instruction tuning, LoRA and PEFT.
  - Preference tuning: RLHF and DPO.
  - Reasoning models, RL with verifiable rewards and test-time compute.
  - **A decision rule: when to fine-tune vs. prompt vs. retrieve.**
- **Hands-on:** A 15 minute walkthrough of [nanochat](https://github.com/karpathy/nanochat), which shows the full pipeline from pretraining to SFT to RL in one repository, instead of live training.
- **Teaching sources:**
  - [CME 295](https://cme295.stanford.edu/syllabus/) L3 and L4
  - [rasbt/reasoning-from-scratch](https://github.com/rasbt/reasoning-from-scratch), Raschka's new book on reasoning models
  - [Raschka slides: *From Conventional LLMs to Reasoning Models to Agents*](https://sebastianraschka.com/pdf/slides/2026-08-llms-to-reasoning-to-agents.pdf) (Aug 2026)
  - [HF LLM Course, ch. 11 (SFT, LoRA, evaluation)](https://huggingface.co/learn/llm-course/chapter11/1) and [ch. 12 (reasoning models with GRPO, Open R1)](https://huggingface.co/learn/llm-course/chapter12/1)
- **Pre-work:** [DataCamp: Introduction to LLMs in Python](https://www.datacamp.com/courses/introduction-to-llms-in-python) (3 h).
- **Homework 1B:** Fine-tune a small model with the [smol course](https://huggingface.co/learn/smol-course/unit0/1) (Unit 1, Instruction Tuning) and compare it with the base model on 20 examples.
- ⚠️ **Risk:** This is the densest session. If it runs long, move scaling laws to a reading.

---

[← Session 2](../02-attention-and-transformers/README.md) · [Overview](../../README.md) · [Session 4 →](../04-apis-and-structured-outputs/README.md)
