# Session 5 · Prompt and context engineering

*Module 2 · Working with LLMs: engineer the inputs and outputs* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 4](../04-apis-and-structured-outputs/README.md) · [Overview](../../README.md) · [Session 6 →](../06-retrieval-augmented-generation/README.md)

---

- **Why here:** Once output is structured, the next lever is what goes **into** the model.
- **Trend check:** "Context engineering" is the 2025 and 2026 framing ([Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents); [CS329Z](https://cs329z.stanford.edu/) L2; [CS224V](https://web.stanford.edu/class/cs224v/schedule.html) on context management).
- **Key topics:**
  - System prompts, few-shot examples and task decomposition.
  - Prompts as versioned code.
  - The context window budget: what goes in (instructions, examples, data, memory, tool results).
  - Context rot and compaction, conversation state, and short vs. long term memory.
  - When long context is enough.
- **Hands-on:** Iterate a system prompt against the test set in the [Claude Console](https://platform.claude.com) or the [OpenAI Playground](https://platform.openai.com/playground), then assemble the context in code.
- **Teaching sources:**
  - [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - [CS25 V6](https://web.stanford.edu/class/cs25/): Andrew Lampinen's talk on generalization from parameters vs. context, a good bridge to "fine-tune vs. context"
- **Pre-work:** [DeepLearning.AI: Context Engineering](https://www.deeplearning.ai/short-courses/context-engineering/), selected lessons.
- **Evaluation habit:** A/B test two prompts on the test set.

---

[← Session 4](../04-apis-and-structured-outputs/README.md) · [Overview](../../README.md) · [Session 6 →](../06-retrieval-augmented-generation/README.md)
