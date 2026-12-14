[← Back to overview](../README.md)

# Tool stack

The principle is **one tool per job**, with code written so the provider can be swapped.

| Job | Tool | Sessions | Priority |
|---|---|---|---|
| Core language | Python + [PyTorch](https://pytorch.org) | All, 2 to 3 for PyTorch | Essential |
| Models, datasets, demos | [Hugging Face](https://huggingface.co/learn): `transformers`, `datasets`, Hub, Spaces | 1 to 4, 6, 10 | Essential (**course backbone**) |
| Hosted LLM | **One** provider: [OpenAI](https://platform.openai.com) or [Claude](https://platform.claude.com) | 4 onward | Essential |
| Local models | [Ollama](https://ollama.com) | 4 | Essential |
| Structured outputs | [Pydantic](https://docs.pydantic.dev) | 4 onward | Essential |
| Vector store | [Chroma](https://docs.trychroma.com) | 6 | Essential |
| Agent framework | [LangGraph](https://docs.langchain.com) | 8 and 9 | Essential (the only framework) |
| Tool protocol | [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | 7 onward | Essential |
| App and deployment | [Gradio](https://www.gradio.app) on HF Spaces; [Streamlit Cloud](https://streamlit.io/cloud) as backup | 10 | Essential |
| Prompt playgrounds | [Claude Console](https://platform.claude.com), [OpenAI Playground](https://platform.openai.com/playground) | 5 | Demo |
| Low code | [Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/) | 12 | Demo |
| Coding agents | Claude Code, Codex, GitHub Copilot | 10 | Allowed for the project |
| *Dropped* | CrewAI, n8n, a second agent framework | | Optional at most |

**Why LangGraph over the OpenAI Agents SDK:** it does not tie the course to one model provider. LangChain v1 is now built on top of it, and DataCamp offers supporting courses that students can take as pre-work.
