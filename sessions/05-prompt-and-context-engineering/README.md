# Session 5 · Prompt and context engineering

*Module 2 · Working with LLMs: engineer and measure the inputs and outputs* · 2 hours

[← Session 4](../04-evaluation-foundations/README.md) · [Overview](../../README.md) · [Session 6 →](../06-retrieval-augmented-generation/README.md)

---

> **By the end of this session, students can** write prompts that are reliable rather than lucky, decide what information goes into the model's context, and prove with numbers that one prompt is better than another.

## Why this session comes here
Once the output is structured (session 3) and the team can measure it (session 4), the next lever is what goes **into** the model. "Context engineering" is the 2025 to 2026 framing: the skill is assembling the right instructions, examples, data and memory, not finding magic words. Industry data shows that most teams still write prompts by hand (see [evidence](../../docs/evidence.md)), so this is a skill students will use immediately.

## Key topics

**Writing a good prompt**
- The anatomy: role, task, context, constraints, output format, examples.
- Zero-shot vs. few-shot (adding examples), and how to pick good examples.
- Step-by-step instructions and asking the model to reason, and when reasoning models make this unnecessary.
- System prompts: personas, tone and brand voice, rules the model must always follow.
- Reducing hallucinations: allow "I don't know", require quotes or sources, separate facts from opinions.

**Prompts as business assets**
- Versioning prompts like code, keeping a prompt library, and testing changes (A/B on the dev set, with the method from session 4).
- Prompt sensitivity: small wording changes, big result changes, and why testing beats intuition.

**Context engineering**
- The context window as a **budget**: instructions, examples, data, memory and tool results all compete for space and cost.
- Ordering and formatting context (sections, tables, delimiters).
- Long-context pitfalls: information "lost in the middle" and quality loss as context grows.
- Conversation state and memory: short-term (this chat) vs. long-term (saved facts); summarizing old turns.
- When long context is enough and retrieval is not needed (preview of session 6).
- Cost tools: shorter prompts and prompt caching.

**Security preview**
- Prompt injection in one example: text in the input that tries to override your instructions (full treatment in session 12).

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:50 | Concepts: prompts as assets |
| 0:50 to 1:20 | Concepts: context engineering |
| 1:20 to 1:55 | Hands-on (below) |
| 1:55 to 2:00 | Wrap-up |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/05-prompt-and-context-engineering/notebook.ipynb)
A prompt playground first, then the notebook. Students read, run and change it; no coding from scratch.
1. In the [Claude Console Workbench](https://support.claude.com/en/articles/8606378-how-to-use-the-workbench) or the [OpenAI Playground](https://platform.openai.com/playground), iterate a system prompt that labels financial news headlines as positive, negative or neutral. No code.
2. In the notebook, run three versions (zero-shot, few-shot with 3 examples, few-shot with 15) on a 200-headline dev set, then write a fourth version.
3. Compare accuracy (with confidence intervals), tokens used and cost. Decide which prompt goes to "production", run it once on a 300-headline test set, and defend it with the numbers.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [zeroshot/twitter-financial-news-sentiment](https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment) | Labeled financial news headlines (10K to 100K rows), short and business relevant. The labels let students measure each prompt version | MIT |

## Hugging Face, free tier
Downloading the dataset is free. The prompt tests run on the course's hosted provider or on a free local model with Ollama.

## Readings and resources
- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) (Sep 2025).
- [Stanford CS25 V6](https://web.stanford.edu/class/cs25/): Andrew Lampinen's talk on what models learn from their parameters vs. from the context, a good bridge to "fine-tune or put it in the prompt?".
- [Stanford CS329Z](https://cs329z.stanford.edu/), lecture 2, and [CS224V](https://web.stanford.edu/class/cs224v/schedule.html) on context management, for instructors who want more depth.

## Suggested pre-work
- [DeepLearning.AI: Context Engineering](https://www.deeplearning.ai/short-courses/context-engineering/) (Chroma). The full course is about 20 hours, so assign **selected lessons only**.

## Evaluation habit
An A/B test of two prompts on the team's dev set, using the paired bootstrap from session 4: report the difference **and** whether it is bigger than random variation. Only the winner is run on the test set.

---

[← Session 4](../04-evaluation-foundations/README.md) · [Overview](../../README.md) · [Session 6 →](../06-retrieval-augmented-generation/README.md)
