"""The part your team replaces: one function that takes a question and returns an answer.

Plug in your workflow, RAG or agent from earlier milestones here. The web interfaces
(app.py for Gradio, streamlit_app.py for Streamlit) and the log stay the same.
"""
import csv
import os
import time
from datetime import datetime, timezone

from openai import OpenAI

# Settings come from environment variables (your Space or Streamlit secrets), never from the code.
# For a free local model: LLM_BASE_URL=http://localhost:11434/v1  LLM_API_KEY=ollama  LLM_MODEL=llama3.2
client = OpenAI(base_url=os.environ.get("LLM_BASE_URL") or None,
                api_key=os.environ.get("LLM_API_KEY") or os.environ.get("OPENAI_API_KEY"))
MODEL = os.environ.get("LLM_MODEL", "gpt-5-mini")

SYSTEM_PROMPT = ("You are Acme Outdoor's customer support assistant. Help only with orders, returns and products. "
                 "Answer in at most three sentences. If you don't know, say so.")

LOG_FILE = "logs.csv"   # shortcut: lost when a hosted app restarts; use a database or a Hub dataset for a real product


def answer(question, history=()):
    """Return the assistant's reply. `history` is the earlier conversation, as role/content dicts."""
    start = time.perf_counter()
    messages = [{"role": "system", "content": SYSTEM_PROMPT}, *history, {"role": "user", "content": question}]
    reply = client.chat.completions.create(model=MODEL, messages=messages)
    text = reply.choices[0].message.content or ""
    log("request", question, text, time.perf_counter() - start, reply.usage.prompt_tokens, reply.usage.completion_tokens)
    return text


def log(kind, question, answer_text, seconds=0.0, tokens_in=0, tokens_out=0):
    """One row per request or feedback click, so you can evaluate real use (session 11)."""
    is_new = not os.path.exists(LOG_FILE)
    with open(LOG_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        if is_new:
            writer.writerow(["time", "kind", "question", "answer", "seconds", "tokens_in", "tokens_out"])
        writer.writerow([datetime.now(timezone.utc).isoformat(), kind, question, answer_text, round(seconds, 2), tokens_in, tokens_out])
