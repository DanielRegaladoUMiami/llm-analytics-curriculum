# Session 2 · Attention and the Transformer architecture

*Module 1 · LLM Foundations: understand the model* · 2 hours

[← Session 1](../01-intro-to-llms/README.md) · [Overview](../../README.md) · [Session 3 →](../03-training-post-training-reasoning/README.md)

---

> **By the end of this session, students can** describe how a transformer turns text into a prediction, explain attention with an everyday analogy, and connect the architecture to cost and speed decisions.

## Why this session comes here
Students should see the architecture before an API hides it. The focus is **intuition and visuals, not math**: these are business analytics students, not engineers. The equations live in an optional appendix.

## Key topics

**From words to meaning in context**
- Embeddings recap, and why one vector per word is not enough ("bank" of a river vs. a bank account).
- Attention as a **weighted lookup**: each word asks a question (query), the other words offer labels (keys) and content (values). Analogy: a search engine inside the sentence.
- **Self-attention**: every word looks at every other word to update its meaning.
- **Causal masking**: a GPT cannot peek at future words, which is why it writes left to right.
- **Multi-head attention**: several "perspectives" at once (grammar, topic, who-refers-to-whom).
- **Positional information**: how the model knows word order.

**The transformer block, as one diagram**
- Attention + feed-forward layer + shortcuts (residual connections) + normalization.
- Stacking blocks: what "a 7-billion-parameter model" means and why size matters.

**GPT end to end**
- Text → tokens → embeddings → transformer blocks → probabilities for the next token → sampling.
- The training objective in one sentence: make the right next token more likely (preview of session 3).

**Architecture choices that show up in business decisions**
- Why long context is expensive (attention grows with the length of the text).
- Encoder models (BERT-style, good for classification and embeddings) vs. decoder models (GPT-style, good for generation).
- Mixture-of-experts in one slide: big models that only use part of themselves per token.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:20 | Interactive demo with [Transformer Explainer](https://github.com/poloclub/transformer-explainer): type a sentence, watch the next-token probabilities change |
| 0:20 to 1:10 | Concepts above, with visuals |
| 1:10 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Homework 1 briefing |

## Suggested hands-on (notebook to be built: students read, run and change it; no coding from scratch)
1. Run Raschka's simplified self-attention on a short business sentence and plot the attention weights as a heat map.
2. Change the sentence and see how the weights shift. Discuss what the model "pays attention to".
3. Count the parameters of a small GPT and compare with well-known model sizes.

## Data
No business dataset is needed: the session is about the mechanism. The notebook uses the short public-domain text that comes with the [Raschka repository](https://github.com/rasbt/LLMs-from-scratch).

## Hugging Face, free tier
Not needed in class. Everything runs locally with PyTorch on a laptop or in free [Google Colab](https://research.google.com/colaboratory/faq.html).

## Readings and resources
- [3Blue1Brown, *Attention in transformers, visually explained*](https://www.3blue1brown.com/lessons/attention).
- [Transformer Explainer](https://github.com/poloclub/transformer-explainer): an interactive GPT-2 in the browser.
- [LLM Visualization](https://github.com/bbycroft/llm-viz): a 3D walk through a GPT, step by step.
- Raschka, chapters 3 and 4 ([code](https://github.com/rasbt/LLMs-from-scratch)).
- Optional, for students who want to go deeper: [Karpathy, Neural Networks: Zero to Hero](https://karpathy.ai/zero-to-hero.html), "Let's build GPT".
- [Stanford CME 295](https://cme295.stanford.edu/syllabus/), lectures 1 and 2.

## Suggested homework 1A (released today, due end of week 2)
**Guided notebook, not coding from scratch.** Students run a small GPT built from Raschka's code (chapters 4 and 5), train it briefly on the sample text, then:
- change two settings (for example, number of layers and training steps) and report what happens to quality and training time;
- write one paragraph explaining each component of the model **in business language**, as if to a manager.

The book's code runs on a regular laptop; no GPU is needed.

## Suggested project checkpoint
**M1 is due at the end of this week.** See the [project guide](../../docs/project.md).

## Evaluation habit
Ask: *if two models give different next-token probabilities, how would you decide which one is "better" for our task?*

---

[← Session 1](../01-intro-to-llms/README.md) · [Overview](../../README.md) · [Session 3 →](../03-training-post-training-reasoning/README.md)
