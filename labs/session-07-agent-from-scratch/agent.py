"""An AI agent from scratch: no framework, about 60 lines of logic.

The whole idea of an agent fits in one loop:

    while not done:
        ask the model what to do next          (reason)
        if it asks for a tool, run the tool    (act)
        give it the result                     (observe)

Usage
-----
Offline, with the scripted mock model (no API key needed):

    python agent.py --mock

With any OpenAI-compatible endpoint (OpenAI, a local Ollama server, the
Hugging Face router, ...), set three environment variables:

    LLM_BASE_URL   e.g. http://localhost:11434/v1 for Ollama (leave unset for OpenAI)
    LLM_API_KEY    your key (any non-empty string for Ollama)
    LLM_MODEL      a model name from that provider that supports tool calling

    python agent.py "Which store is underperforming, and why?"
"""
from __future__ import annotations

import argparse
import json
import os
from dataclasses import dataclass, field
from typing import Any

from tools import TOOL_SCHEMAS, execute_tool

SYSTEM_PROMPT = """You are a retail analytics assistant for Acme Outdoor.
Answer with numbers from the tools, never from memory.
Call list_stores if you need store ids. Keep the final answer under 150 words
and end with one concrete next step for a store manager."""

DEFAULT_QUESTION = "Which store is underperforming this quarter, and what is driving it?"


@dataclass
class AgentResult:
    answer: str
    steps: int
    stopped_by: str  # "answer" or "max_steps"
    trace: list[dict[str, Any]] = field(default_factory=list)


def run_agent(question: str, client: Any, model: str, max_steps: int = 6, verbose: bool = True) -> AgentResult:
    messages: list[dict[str, Any]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": question},
    ]
    trace: list[dict[str, Any]] = []

    for step in range(1, max_steps + 1):
        # 1. Reason: ask the model for the next move.
        response = client.chat.completions.create(model=model, messages=messages, tools=TOOL_SCHEMAS)
        message = response.choices[0].message

        # 2. No tool requested: the model has answered. Stop.
        if not message.tool_calls:
            trace.append({"step": step, "type": "answer"})
            return AgentResult(message.content or "", step, "answer", trace)

        # 3. Act: record the request, run each tool, and send back the results (observe).
        messages.append(
            {
                "role": "assistant",
                "content": message.content or "",
                "tool_calls": [
                    {"id": c.id, "type": "function", "function": {"name": c.function.name, "arguments": c.function.arguments}}
                    for c in message.tool_calls
                ],
            }
        )
        for call in message.tool_calls:
            result = execute_tool(call.function.name, call.function.arguments)
            trace.append({"step": step, "type": "tool", "name": call.function.name, "args": call.function.arguments,
                          "ok": "error" not in result})
            if verbose:
                status = "ok" if "error" not in result else result["error"]
                print(f"  step {step}: {call.function.name}({call.function.arguments}) -> {status}")
            messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})

    # 4. Termination condition: never loop forever.
    return AgentResult("Stopped: reached the step limit without an answer.", max_steps, "max_steps", trace)


def make_client(mock: bool) -> tuple[Any, str]:
    if mock:
        from mock_llm import MockLLM

        return MockLLM(), "mock"
    from openai import OpenAI

    model = os.environ.get("LLM_MODEL")
    if not model:
        raise SystemExit("Set LLM_MODEL (and LLM_API_KEY / LLM_BASE_URL), or run with --mock.")
    client = OpenAI(base_url=os.environ.get("LLM_BASE_URL") or None, api_key=os.environ.get("LLM_API_KEY"))
    return client, model


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Agent from scratch: Acme Outdoor sales analyst")
    parser.add_argument("question", nargs="?", default=DEFAULT_QUESTION)
    parser.add_argument("--mock", action="store_true", help="use the scripted offline model")
    parser.add_argument("--max-steps", type=int, default=6)
    args = parser.parse_args()

    client, model = make_client(args.mock)
    print(f"Question: {args.question}\n")
    result = run_agent(args.question, client, model, max_steps=args.max_steps)
    print(f"\nAnswer ({result.steps} steps, stopped by {result.stopped_by}):\n{result.answer}")
