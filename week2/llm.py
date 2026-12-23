import os 
import time
from dotenv import load_dotenv
from openai import OpenAI
from openai import APIStatusError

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

def chat_with_retry(client, model, messages, tools=None, tool_choice=None):
    delays = [1, 2, 4]

    for attempt in range(4):
        try:
            request = dict(
                model=model,
                messages=messages,
            )
            if tools is not None:
                request["tools"] = tools
            if tool_choice is not None:
                request["tool_choice"] = tool_choice
            response = client.chat.completions.create(**request)
            message = response.choices[0].message
            return response if tools is not None else message.content

        except APIStatusError as e:
            status = e.status_code

            
            if status != 429 and not (500 <= status < 600):
                raise

            if attempt == 3:
                raise

            delay = delays[attempt]
            print(f"Temporary error ({status}). Retrying in {delay}s...")
            time.sleep(delay)

def chat(messages, provider="gemini", tools=None, tool_choice=None):
    if provider not in PROVIDERS:
        raise ValueError(f"Unknown provider: {provider}")


    config = PROVIDERS[provider]

    if not config["api_key"]:
        raise ValueError(f"Missing API key for {provider}")

    client = OpenAI(
        max_retries=0,
        base_url=config["base_url"],
        api_key=config["api_key"],
    )

    return chat_with_retry(
        client,
        config["model"],
        messages,
        tools=tools,
        tool_choice=tool_choice,
    )


def reliable_chat(messages, provider="gemini"):
    try:
        return chat(messages, provider=provider)

    except APIStatusError as e:
        status = e.status_code


        if provider == "gemini" and (
            status == 429 or 500 <= status < 600
        ):
            print("Gemini failed. Switching to Groq...")
            return chat(messages, provider="groq")

        raise


if __name__=="__main__":
   import time

   prompts = [
    "Explain Python functions in simple words.",
    "What is difference between a list and a tuple in Python?",
    "Give me three practical uses of AI agnets.",
   ]

   providers = ["gemini", "groq", "openrouter", "ollama"]

   print("\n=========== PROVIDER BENCHMARK ============\n")

   for provider in providers:
    print(f"\nProvider: {provider}")
    print("-" * 50)

    for i, prompt in enumerate(prompts, start=1):
        messages = [
            {"role": "user", "content": prompt}
        ]

        try:
            start = time.perf_counter()
            answer = chat(messages, provider=provider)
            latency = time.perf_counter() - start

            print(f"Prompt {i}:")
            print(f"Latency: {latency:.2f} seconds")
            print(f"Response Length: {len(answer)} characters")
            print()

        except Exception as e:
            print(f"Prompt {i} failed: {e}")
            print()
