from types import SimpleNamespace 
from unittest.mock import MagicMock 

import httpx
from unittest.mock import patch 
from openai import RateLimitError
from week2.llm import reliable_chat
from week2.llm import chat_with_retry 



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
<<<<<<< HEAD
    print("Calls:", mock_chat.call_args_list)


    client = MagicMock()

    client.chat.completions.create.side_effect = [
        error,
        error,
        error,
        type("Result", (), {
            "choices": [
                type("choice", (), {
                    "message": type("Message", (), {
                        "content": "Success after retries!"
                    })()
                })()
            ]
        })()
    ]

with patch ("week2.llm.time.sleep") as mock_sleep:
    result = chat_with_retry(client, "test-model", messages)

    print("\n Retry result:", result)
    print("Retry delays:", [c.args[0] for c in mock_sleep.call_args_list])
    print("Total API attempts:", client.chat.completions.create.call_count)
    print("Calls:", mock_chat.call_args_list)

