import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

PROVIDERS = {
    "gemini": {
        "base_url": "https://generativelanguage.googleapis.com/v1beta/openai/",
        "api_key": os.getenv("GEMINI_API_KEY"),
        "model": "gemini-3.5-flash-lite",
    },

    "groq": {
        "base_url": "https://api.groq.com/openai/v1",
        "api_key": os.getenv("GROQ_API_KEY"),
        "model": "openai/gpt-oss-20b",
    },   

    "openrouter": {
        "base_url": "https://openrouter.ai/api/v1",
        "api_key": os.getenv("OPENROUTER_API_KEY"),
        "model": "openrouter/free",
    },     

    "ollama": {
        "base_url": "http://localhost:11434/v1",
        "api_key": "ollama",
        "model": "qwen3:4b",
    },
}

def chat(messages, provider="gemini"):
    if provider not in PROVIDERS:
        raise ValueError(f"Unknown provider: {provider}")


    config = PROVIDERS[provider]

    if not config["api_key"]:
        raise ValueError(f"Missing API key for {provider}")

    client = OpenAI(
        base_url=config["base_url"],
        api_key=config["api_key"],
    )

    response = client.chat.completions.create(
        model=config["model"],
        messages=messages,
    )

    return response.choices[0].message.content

if __name__=="__main__":
    messages = [
        {"role": "user", "content": "Explain Python functions simply."}
    ]

    answer = chat(messages, provider="openrouter")
    print(answer)
