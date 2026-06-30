# maf-hello-world

A Hello World project using the **Microsoft Agent Framework** (MAF / [AutoGen](https://github.com/microsoft/autogen)) in Python, with **[OpenRouter](https://openrouter.ai)** as the LLM client.

## What is MAF / AutoGen?

AutoGen is Microsoft's open-source framework for building multi-agent AI applications. Agents can converse with each other and with humans, and can leverage any OpenAI-compatible LLM backend — including OpenRouter, which gives you access to dozens of models (GPT-4o, Claude, Mistral, Llama, etc.) through a single API key.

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
User (to MAF_Assistant):

Hello! Please introduce yourself.

--------------------------------------------------------------------------------
MAF_Assistant (to User):

Hello, World! I'm MAF_Assistant, an AI built with Microsoft's AutoGen framework —
an open-source toolkit that makes it easy to create collaborative multi-agent AI
applications powered by large language models.

--------------------------------------------------------------------------------
```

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
