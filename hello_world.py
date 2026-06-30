"""Hello World example using the Microsoft Agent Framework (AutoGen / MAF)
with OpenRouter as the LLM backend.

Usage:
    1. Copy .env.example to .env and set OPENROUTER_API_KEY.
    2. pip install -r requirements.txt
    3. python hello_world.py
"""

import asyncio
import os

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_core.models import ModelInfo
from autogen_ext.models.openai import OpenAIChatCompletionClient
from dotenv import load_dotenv

load_dotenv()

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY")
if not OPENROUTER_API_KEY:
    raise EnvironmentError(
        "OPENROUTER_API_KEY is not set. "
        "Copy .env.example to .env and add your OpenRouter API key."
    )

MODEL = os.environ.get("OPENROUTER_MODEL", "openai/gpt-4o-mini")

# OpenRouter exposes an OpenAI-compatible REST API.
# model_info is required when using a custom base_url so that AutoGen knows
# the capabilities of the model. The values below match openai/gpt-4o-mini;
# adjust them if you set OPENROUTER_MODEL to a different model.
model_client = OpenAIChatCompletionClient(
    model=MODEL,
    api_key=OPENROUTER_API_KEY,
    base_url="https://openrouter.ai/api/v1",
    model_info=ModelInfo(
        vision=False,
        function_calling=True,
        json_output=True,
        family="unknown",
        structured_output=True,
    ),
)

assistant = AssistantAgent(
    name="MAF_Assistant",
    model_client=model_client,
    system_message=(
        "You are a helpful assistant built with the Microsoft Agent Framework (MAF / AutoGen). "
        "Greet the user with a friendly 'Hello, World!' and give a one-sentence description "
        "of what AutoGen is."
    ),
)


async def main() -> None:
    await Console(
        assistant.run_stream(task="Hello! Please introduce yourself.")
    )
    await model_client.close()


if __name__ == "__main__":
    asyncio.run(main())