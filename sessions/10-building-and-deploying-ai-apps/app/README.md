[← Session 10](../README.md) · [Overview](../../../README.md)

# App template: one assistant, two interfaces

A minimal chat app that teams adapt for their project. The same assistant runs behind a **Gradio** interface and a **Streamlit** interface, so you can compare them and publish whichever fits.

| File | What it is | What you change |
|---|---|---|
| [`assistant.py`](assistant.py) | The `answer()` function, the model settings and a request log | **Plug in your workflow, RAG or agent here** |
| [`app.py`](app.py) | Gradio chat with thumbs up and down | Usually nothing |
| [`streamlit_app.py`](streamlit_app.py) | Streamlit chat with thumbs up and down | Usually nothing |
| `requirements.txt` | The packages to install | Add what your assistant needs |

Every request and every thumbs up or down is written to `logs.csv`, with time, tokens and seconds. That is the data you evaluate in session 11.

## 1. Run it on your laptop

```bash
pip install -r requirements.txt

# a free local model with Ollama (run `ollama pull llama3.2` once)
export LLM_BASE_URL=http://localhost:11434/v1 LLM_API_KEY=ollama LLM_MODEL=llama3.2
# or the course's hosted provider:  export LLM_API_KEY=your-key LLM_MODEL=gpt-5-mini

python app.py                      # Gradio: open the link it prints
streamlit run streamlit_app.py     # Streamlit
```

On Windows, use `set NAME=value` instead of `export`.

## 2. Publish it (free options)

**Keys go in the platform's secrets, never in the code or the repository.**

| Your app... | Publish on | How |
|---|---|---|
| calls a hosted model (an API) | [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud) (free) | Push this folder to a GitHub repository, create an app that points to `streamlit_app.py`, and add `LLM_API_KEY` and `LLM_MODEL` under *Advanced settings > Secrets* |
| runs an open model from the Hub | A Hugging Face Space on [ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu) (free for verified accounts older than 30 days, with a daily GPU quota) | Create a Gradio Space, upload these files, and follow the ZeroGPU guide to load the model. Settings go under *Settings > Variables and secrets* |

Gradio and Docker Spaces on plain CPU hardware now require a PRO account, which is why an app that only calls an API goes to Streamlit Community Cloud. See [Hugging Face and data](../../../docs/hugging-face-and-data.md).

**Only public or synthetic data goes into a published app.**

## 3. One-page cost estimate (fill it in)

| Item | Your number |
|---|---|
| Users per month | 1,000 |
| Questions per user per month | |
| Tokens per question, in and out (from `logs.csv`) | |
| Price per million tokens, in and out | |
| **Model cost per month** = questions × tokens × price | |
| Hosting | $0 on the free options above |
| Seconds per answer (from `logs.csv`) | |
| What would cut cost by half? (smaller model, shorter context, caching) | |
