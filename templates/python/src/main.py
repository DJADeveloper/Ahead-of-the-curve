"""Minimal starting point: one Claude call, with token usage printed."""
import os

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

MODEL = os.environ.get("CLAUDE_MODEL", "claude-haiku-5-5")


def build_prompt(task: str) -> str:
    return f"Answer in one short paragraph.\n\nTask: {task}"


def run(task: str) -> str:
    client = Anthropic()
    msg = client.messages.create(
        model=MODEL,
        max_tokens=500,
        messages=[{"role": "user", "content": build_prompt(task)}],
    )
    print(f"model={MODEL} input_tokens={msg.usage.input_tokens} output_tokens={msg.usage.output_tokens}")
    return msg.content[0].text


if __name__ == "__main__":
    print(run("Say hello and name one thing a plat review checks."))
