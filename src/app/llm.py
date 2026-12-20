"""Minimal LLM helper. Swap the provider here and nothing else changes."""

import os

from dotenv import load_dotenv

DEFAULT_MODEL = "claude-sonnet-5-5"


def build_messages(prompt: str) -> list[dict[str, str]]:
    """Build the message list for a single-turn prompt."""
    if not prompt.strip():
        raise ValueError("prompt must not be empty")
    return [{"role": "user", "content": prompt}]


def ask(prompt: str, model: str | None = None, max_tokens: int = 512) -> str:
    """Send one prompt to the model and return the text reply."""
    from anthropic import Anthropic

    load_dotenv()
    client = Anthropic()  # reads ANTHROPIC_API_KEY from the environment
    response = client.messages.create(
        model=model or os.getenv("LLM_MODEL", DEFAULT_MODEL),
        max_tokens=max_tokens,
        messages=build_messages(prompt),
    )
    usage = response.usage
    print(f"[tokens] in={usage.input_tokens} out={usage.output_tokens}")
    return "".join(block.text for block in response.content if block.type == "text")
