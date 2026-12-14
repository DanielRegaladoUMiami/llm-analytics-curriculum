# Session 2 · Attention and the Transformer architecture

*Module 1 · LLM Foundations: understand the model* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 1](../01-intro-to-llms/README.md) · [Overview](../../README.md) · [Session 3 →](../03-training-post-training-reasoning/README.md)

---

- **Why here:** Students should see the architecture before APIs hide it, and Homework 1 needs time to run.
- **Trend check:** Still core in [CME 295](https://cme295.stanford.edu/syllabus/) L1 and L2, [CS224N](https://web.stanford.edu/class/cs224n/) and [CS336](https://cs336.stanford.edu/).
- **Key topics:**
  - Self-attention, Q/K/V, causal masking and multi-head attention.
  - Positional encoding (RoPE), the transformer block and the GPT architecture.
  - A brief mention of MoE, GQA and the KV cache, framed as "why inference costs what it costs".
- **Hands-on:** Implement simplified self-attention (Raschka ch. 3 notebook).
- **Teaching sources:**
  - Raschka ch. 3 and 4 ([repo](https://github.com/rasbt/LLMs-from-scratch))
  - [Karpathy, Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html), the "Let's build GPT" lecture
  - [CME 295](https://cme295.stanford.edu/syllabus/) L1 and L2, and the [CME 295 cheatsheet](https://github.com/afshinea/stanford-cme-295-transformers-large-language-models)
- **Homework 1A released:** Assemble and train a small GPT using scaffolded notebooks (Raschka ch. 4 and 5). Due at the end of week 2. The book's code is designed to run on a regular laptop, so no GPU is required.
- **Project milestone M1** is due (see [project guide](../../docs/project.md)).

### Project checkpoint
Milestone **M1** is due at the end of this week. See the [project guide](../../docs/project.md).

---

[← Session 1](../01-intro-to-llms/README.md) · [Overview](../../README.md) · [Session 3 →](../03-training-post-training-reasoning/README.md)
