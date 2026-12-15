[← Back to overview](../README.md)

# Tool stack

The principle is **one tool per job**, with code written so the provider can be swapped.

| Job | Tool | Sessions | Priority |
|---|---|---|---|
| Core language | Python + [PyTorch](https://pytorch.org) | All; PyTorch only in session 2 and homework 1 | Essential |
| Models, datasets, demos | [Hugging Face](https://huggingface.co/learn) **free tier**: `transformers`, `datasets`, Hub, ZeroGPU Spaces (see [what is free](hugging-face-and-data.md)) | 1 to 6, 9 to 12 | Essential (**course backbone**) |
| Hosted LLM | **One** provider: [OpenAI](https://developers.openai.com/api/docs/guides/structured-outputs) or [Claude](https://platform.claude.com), paid from the course budget | 3 onward | Essential |
| Local models (free) | [Ollama](https://docs.ollama.com/API/openai-compatibility) | 3 onward | Essential |
| Structured outputs | [Pydantic](https://docs.pydantic.dev) | 3 onward | Essential |
| Evaluation | pandas, [scikit-learn metrics](https://scikit-learn.org/stable/modules/model_evaluation.html) and a simple bootstrap; no extra evaluation tool | 4 onward | Essential |
| Vector store | [Chroma](https://docs.trychroma.com/docs/overview/getting-started) | 6 | Essential |
| Agent framework | [LangGraph](https://docs.langchain.com/oss/python/langgraph/overview) | 8 | Essential (the only framework) |
| Tool protocol | [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | 7 onward | Essential |
| App and deployment | [Gradio](https://www.gradio.app) and Streamlit, in one [app template](../sessions/10-building-and-deploying-ai-apps/app/README.md); published on [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud) (apps that call an API) or a ZeroGPU Space (apps that run a Hub model) | 10 | Essential |
| Prompt playgrounds | [Claude Console Workbench](https://support.claude.com/en/articles/8606378-how-to-use-the-workbench), [OpenAI Playground](https://platform.openai.com/playground) | 5 | Demo |
| Low code | [Copilot Studio](https://learn.microsoft.com/en-us/microsoft-copilot-studio/overview) | 12 | Instructor demo (needs a Microsoft license) |
| Coding agents | Claude Code, Codex, GitHub Copilot | 10 | Allowed for the project |
| *Not used* | Hugging Face Inference Providers (no free credits), CrewAI, n8n, a second agent framework | | Optional at most |

**Why LangGraph over the OpenAI Agents SDK:** it does not tie the course to one model provider. LangChain v1 is now built on top of it, and DataCamp offers supporting courses that students can take as pre-work.
