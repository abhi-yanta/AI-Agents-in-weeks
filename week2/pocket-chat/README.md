# Pocket Chat

A multi-provider AI chatbot built with Python as part of the AI Agents 8 Weeks course.

## Features
- AI conversation using Gemini.
- Automatic Groq fallback.
- Exponential backoff retry (1s, 2s, 4s).
- Persistent memory using JSON.
- Save and load chat history.
- Structured task extraction using Pydantic.
- Multiple LLM providers.

## Supported Providers

| Provider | Model |
|---|---|
| Gemini | gemini-3.5-flash-lite |
| Groq | openai/gpt-oss-20b |
| OpenRouter | openrouter/free |
| Ollama | qwen3:4b |

## Commands

| Command | Purpose |
|---|---|
| `/help` | Show commands |
| `/save` | Save chat |
| `/load` | Load latest chat |
| `/remember` | Save a fact |
| `/recall` | Recall a fact |
| `/memory` | Show saved facts |
| `/extract` | Extract a task |
| `/reset` | Clear conversation |
| `/exit` | Exit |

## Installation

Install dependencies:

```bash
uv sync
```

Configure API keys in `.env`.

Run Pocket Chat using the project root:

```powershell
uv run --link-mode=copy python -c "import sys, runpy; sys.path.insert(0, '.'); runpy.run_path('week2/pocket-chat/main.py', run_name='__main__')"
```

Add a screenshot or GIF demonstrating Pocket Chat.

## How Pocket Chat Remembers

1. The Week 1 Memory class stores facts in a Python dictionary.
2. Pocket Chat saves those facts to `memory.json`.
3. On startup, `load_memory()` restores saved facts.
4. Chat messages are stored in the `history` list.
5. `/save` stores chat history as JSON, and `/load` restores it.

## Free-Tier Limits

Limits depend on provider, model, and account.

| Provider | Limit information |
|---|---|
| Gemini | [Official rate limits](https://ai.google.dev/gemini-api/docs/rate-limits) |
| Groq | [Official rate limits](https://console.groq.com/docs/rate-limits) |
| OpenRouter | [Official limits](https://openrouter.ai/docs/limits) |
| Ollama | Runs locally; limits depend on your hardware. |

## Project

Part of AI Agents 8 Weeks — Week 2.
