import httpx
from unittest.mock import patch 
from openai import RateLimitError
from week2.llm import reliable_chat

messages = [{"role": "user", "content": "Hello"}]

request = httpx.Request("POST", "https://example.com")
response = httpx.Response(429, request=request)

error = RateLimitError(
    "Simulated Gemini 429",
    response=response,
    body=None
)

with patch("week2.llm.chat") as mock_chat:
    mock_chat.side_effect = [
        error,
        "Hello from Groq!"
    ]

    result = reliable_chat(messages)

    print("Final result:", result)
    print("Calls:", mock_chat.call_args_list)