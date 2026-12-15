"""Streamlit chat app: run it with `streamlit run streamlit_app.py`, or publish it on Streamlit Community Cloud."""
import streamlit as st

from assistant import answer, log

st.title("Acme Outdoor assistant")
history = st.session_state.setdefault("history", [])


def save_feedback(i):
    liked = st.session_state[f"feedback-{i}"] == 1
    log("thumbs up" if liked else "thumbs down", history[i - 1]["content"], history[i]["content"])


for i, message in enumerate(history):
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message["role"] == "assistant":
            st.feedback("thumbs", key=f"feedback-{i}", on_change=save_feedback, args=(i,))

if question := st.chat_input("Ask about orders, returns or products"):
    reply = answer(question, list(history))
    history += [{"role": "user", "content": question}, {"role": "assistant", "content": reply}]
    st.rerun()
