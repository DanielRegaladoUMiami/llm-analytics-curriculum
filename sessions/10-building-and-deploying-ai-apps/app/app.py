"""Gradio chat app: run it with `python app.py`, or publish it as a Hugging Face Space."""
import gradio as gr

from assistant import answer, log


def as_text(content):
    # Gradio stores message content as text, as a part like {"type": "text", "text": ...}, or as a list of parts
    if isinstance(content, str):
        return content
    if isinstance(content, dict):
        return content.get("text", "")
    return " ".join(as_text(part) for part in content)


def respond(message, history):
    return answer(message, [{"role": m["role"], "content": as_text(m["content"])} for m in history])


def save_feedback(data: gr.LikeData):
    log("thumbs up" if data.liked else "thumbs down", "", as_text(data.value))


with gr.Blocks(title="Acme Outdoor assistant") as demo:
    chat = gr.ChatInterface(respond, title="Acme Outdoor assistant",
                            examples=["How do I return a tent?", "Do you ship to Canada?"])
    chat.chatbot.like(save_feedback)

if __name__ == "__main__":
    demo.launch()
