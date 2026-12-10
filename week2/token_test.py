
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL = "gemini-3.5-flash-lite"

client = genai.Client()

# Message to count
message = "Artificial Intelligence is changing the world."

# Count tokens
result = client.models.count_tokens(
    model=MODEL,
    contents=message
)

print("Message:", message)
print("Token count:", result.total_tokens)


# Try counting a longer message
long_message = """
Artificial Intelligence is a branch of computer science
that focuses on building machines capable of performing
tasks that normally require human intelligence.
"""

result = client.models.count_tokens(
    model=MODEL,
    contents=long_message
)

print("\nLong message token count:", result.total_tokens)
