# maf-hello-world

A Hello World project using the **Microsoft Agent Framework** (MAF / [agent-framework](https://github.com/microsoft/agent-framework)) in Python, with **[OpenRouter](https://openrouter.ai)** as the LLM client.

## What is MAF?

Microsoft Agent Framework (MAF) is Microsoft's open-source framework for building AI agents and multi-agent applications with a unified provider model. In this project, we use an OpenAI-compatible MAF provider pointed at OpenRouter to access many models through one API key.

## Requirements

- Python 3.9+
- An [OpenRouter API key](https://openrouter.ai/keys)

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/navarrowebapi/maf-hello-world.git
cd maf-hello-world

# 2. Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API key
cp .env.example .env
# Edit .env and set OPENROUTER_API_KEY=<your-key>
```

## Run

```bash
python hello_world.py
```

You should see output similar to:

```
User:

Hello! Please introduce yourself.

Assistant:

Hello, World! I'm MAF_Assistant, an AI built with Microsoft's Agent Framework,
an open-source toolkit for creating robust AI agent applications.

```

## Implementation note

The sample in [hello_world.py](hello_world.py) uses current MAF public imports:

- `from agent_framework import Agent`
- `from agent_framework.openai import OpenAIChatClient`

No `autogen_agentchat` import is required.

## Configuration

| Environment variable  | Default              | Description                                      |
|-----------------------|----------------------|--------------------------------------------------|
| `OPENROUTER_API_KEY`  | *(required)*         | Your OpenRouter API key                          |
| `OPENROUTER_MODEL`    | `openai/gpt-4o-mini` | Any model slug available on OpenRouter           |

## Project structure

```
maf-hello-world/
├── hello_world.py    # Main entry point — MAF agents + OpenRouter config
├── requirements.txt  # Python dependencies
├── .env.example      # Environment variable template
└── README.md
```
