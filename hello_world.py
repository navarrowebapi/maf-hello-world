"""Hello World example using Microsoft Agent Framework (MAF)
directly with OpenRouter as the LLM backend.

Usage:
    1. Copy .env.example to .env and set OPENROUTER_API_KEY.
    2. pip install -r requirements.txt
    3. python hello_world.py
"""

import asyncio
import os

from agent_framework import Agent
from agent_framework.openai import OpenAIChatClient
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise EnvironmentError(
        "OPENROUTER_API_KEY is not set. "
        "Copy .env.example to .env and add your OpenRouter API key."
    )

MODEL = os.environ.get("OPENROUTER_MODEL", "openai/gpt-4o-mini")

SYSTEM_MESSAGE = (
    "You are a helpful assistant built with the Microsoft Agent Framework (MAF). "
    "Greet the user with a friendly 'Hello, World!' and give a one-sentence description "
    "of what MAF is."
)


def create_client() -> OpenAIChatClient:
    """Create an OpenAI-compatible chat client pointing to OpenRouter."""
    return OpenAIChatClient(
        model=MODEL,
        api_key=OPENROUTER_API_KEY,
        base_url="https://openrouter.ai/api/v1",
    )


def create_agent(client: OpenAIChatClient) -> Agent:
    """Build an Agent instance using the current MAF API."""
    return Agent(
        name="MAF_Assistant",
        client=client,
        instructions=SYSTEM_MESSAGE,
    )


def extract_text(response: object) -> str:
    """Extract readable text from common MAF response object shapes."""
    for attr in ("content", "text", "message", "output"):
        value = getattr(response, attr, None)
        if isinstance(value, str) and value.strip():
            return value
    return str(response)


async def main() -> None:
    client = create_client()
    assistant = create_agent(client)
    task = "Olá, o que você pode fazer?"
    response = await assistant.run(task)
    print("User:")
    print(task)
    print("\nAssistant:")
    print(extract_text(response))


if __name__ == "__main__":
    asyncio.run(main())