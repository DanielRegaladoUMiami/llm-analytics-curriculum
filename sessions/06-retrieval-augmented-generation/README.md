# Session 6 · Retrieval-augmented generation (RAG)

*Module 2 · Working with LLMs: engineer and measure the inputs and outputs* · 2 hours

[← Session 5](../05-prompt-and-context-engineering/README.md) · [Overview](../../README.md) · [Session 7 →](../07-tool-calling-agent-loop-mcp/README.md)

---

> **By the end of this session, students can** build a question-answering assistant over company documents, make it cite its sources, measure whether it retrieves the right passages, and decide when RAG is the right tool.

## Why this session comes here
RAG is context engineering for information that does not fit in the window, or that changes. It is still in every 2026 syllabus, but **as one part of context and agents**, not the center of the course (CME 295 L7, CS224N, CS329Z L3).

## Key topics

**Why RAG**
- The model does not know your private, recent or detailed documents.
- Grounding answers in sources, with citations a manager can check.

**The pipeline, step by step**
- Ingest and parse documents (PDF, Word, web pages), and why tables and scanned PDFs are hard.
- **Chunking**: splitting documents into passages, with size, overlap and keeping section titles.
- **Embeddings** (free models from the Hub) and a vector store ([Chroma](https://docs.trychroma.com/docs/overview/getting-started)).
- Retrieval: keyword search vs. semantic search vs. **hybrid** search, plus **reranking**.
- Metadata filters: company, year, department, access rights.
- Generation: "answer only from these passages and cite them".

**Modern variants**
- **Agentic RAG**: retrieval becomes a tool the model calls when needed, with query rewriting.
- RAG vs. long context vs. fine-tuning: a decision table.

**Evaluating RAG**
- Retrieval quality: did the right passage come back (recall@k)?
- Answer quality: is the answer supported by the passages (faithfulness), and does it answer the question (relevance)?

**Enterprise reality**
- Common failures: bad chunking, outdated documents, duplicated versions, tables.
- Document permissions: users must only retrieve what they are allowed to see.
- Keeping the index fresh.

## Suggested in-class plan
| Time | Activity |
|---|---|
| 0:00 to 0:50 | Concepts: pipeline and variants |
| 0:50 to 1:05 | Concepts: evaluation and enterprise reality |
| 1:05 to 1:50 | Hands-on (below) |
| 1:50 to 2:00 | Project checkpoint briefing |

## Hands-on: [the notebook](notebook.ipynb) · [open in Colab](https://colab.research.google.com/github/DanielRegaladoUMiami/llm-analytics-curriculum/blob/main/sessions/06-retrieval-augmented-generation/notebook.ipynb)
Students read, run and change it; no coding from scratch.
1. Index the 2022 annual reports (10-K) of AMD, American Express and Boeing from FinanceBench.
2. Ask FinanceBench's 21 questions about them, comparing keyword, semantic and hybrid search. The dataset includes the **evidence passage** for each one, so students can check whether retrieval found it.
3. Change one setting (chunk size, number of passages, hybrid search on or off) and compare recall@k and answer accuracy.

## Data
| Dataset | Why it fits | License |
|---|---|---|
| [PatronusAI/financebench](https://huggingface.co/datasets/PatronusAI/financebench) | 150 questions about public companies' SEC filings, each with the correct answer **and the evidence passage**. The PDFs are in the [FinanceBench GitHub repository](https://github.com/patronus-ai/financebench) | CC BY-NC 4.0 (fine for teaching, not for commercial use) |

## Hugging Face, free tier
Free: the dataset, an embedding model from the Hub, and running both locally or in free Colab. Chroma is free and runs locally.

## Readings and resources
- [Stanford CS329T syllabus](https://web.stanford.edu/class/cs329t/syllabus.html): public slides on building and evaluating RAG.
- [Stanford CS329Z](https://cs329z.stanford.edu/), lecture 3 (RAG and agentic RAG).
- [HF Agents Course](https://huggingface.co/learn/agents-course/unit0/introduction), unit 3 (agentic RAG).
- [Chroma: getting started](https://docs.trychroma.com/docs/overview/getting-started).

## Suggested pre-work
- [DataCamp: Retrieval Augmented Generation (RAG) with LangChain](https://www.datacamp.com/courses/retrieval-augmented-generation-rag-with-langchain) (3 h).

## Suggested project checkpoint
**M3 is due at the end of this week:** context engineering and RAG over the team's own documents, reporting recall@k on their test set. See the [project guide](../../docs/project.md).

## Evaluation habit
Two numbers, always reported separately: **did we retrieve the right passage**, and **was the answer faithful to it**.

---

[← Session 5](../05-prompt-and-context-engineering/README.md) · [Overview](../../README.md) · [Session 7 →](../07-tool-calling-agent-loop-mcp/README.md)
