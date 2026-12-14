# Session 6 · Retrieval-augmented generation

*Module 2 · Working with LLMs: engineer the inputs and outputs* · 2 hours · Suggested split: ~70 min concepts, ~40 min hands-on, ~10 min project and evaluation habit

[← Session 5](../05-prompt-and-context-engineering/README.md) · [Overview](../../README.md) · [Session 7 →](../07-tool-calling-agent-loop-mcp/README.md)

---

- **Why here:** Retrieval is context engineering when the information does not fit in the window.
- **Trend check:** RAG is in every syllabus, but **as part of context and agents**: CME 295 L7, CS224N "Agents, tool use and RAG", and CS329Z L3, which includes agentic RAG. [CS329T](https://web.stanford.edu/class/cs329t/syllabus.html) pairs RAG with evaluation.
- **Key topics:**
  - Embeddings, chunking and vector stores ([Chroma](https://docs.trychroma.com)).
  - **Hybrid search** (BM25 + vectors), reranking and metadata filters.
  - Grounding and citations.
  - **Agentic RAG**, where retrieval becomes a tool.
  - RAG vs. long context.
- **Hands-on:** RAG over the Acme Outdoor catalog and policies, measuring recall@k and faithfulness.
- **Teaching sources:**
  - [CS329T syllabus](https://web.stanford.edu/class/cs329t/syllabus.html) (public slides)
  - [CS329Z](https://cs329z.stanford.edu/) L3
  - [HF Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction), Unit 3 (agentic RAG)
- **Pre-work:** [DataCamp: Retrieval Augmented Generation (RAG) with LangChain](https://www.datacamp.com/courses/retrieval-augmented-generation-rag-with-langchain) (3 h).
- **Evaluation habit:** Retrieval recall@k and answer faithfulness.

### Project checkpoint
Milestone **M3** is due at the end of this week. See the [project guide](../../docs/project.md).

---

[← Session 5](../05-prompt-and-context-engineering/README.md) · [Overview](../../README.md) · [Session 7 →](../07-tool-calling-agent-loop-mcp/README.md)
