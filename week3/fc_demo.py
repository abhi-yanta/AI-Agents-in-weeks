import json
import sys

from week2.llm import reliable_chat
from pocket_agent.tools import calc, weather_for

# Select the provider: "gemini" or "groq"
PROVIDER = "gemini"




# 1. Declare tools using OpenAI-compatible JSON schemas
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "Name of the city"
                    }
                },
                "required": ["city"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Calculate a basic mathematical expression.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "Example: 25 * 4"
                    }
                },
                "required": ["expression"]
            }
        } 
    }
]

# 2. Connect model tool names to actual Python functions
def execute_tool(name, arguments):

    if name == "get_weather":
        return weather_for(arguments["city"])

    elif name == "calculator":
        return calc(arguments["expression"])

    else:
        raise ValueError(f"Unknown tool: {name}")

# 3. Start the function-calling conversation
def run_agent(user_input):

    messages = [
        {
            "role": "user",
            "content": user_input
        }
    ]

    for _ in range(5):

        print("\nSending messages to", PROVIDER)

        response = reliable_chat(
            messages,
            provider=PROVIDER,
            tools=TOOLS,
            return_message=True
        )
        # Display the model's response
        print("Assistant response:", response)

     # If there are no tool calls, show the final answer
        if not response.tool_calls:
            print("\nFinal answer:", response.content)
            return

    # Save the assistant's tool-call message
        messages.append(
            response.model_dump(exclude_none=True)
        )

        # 4. Execute each requested tool
        for tool_call in response.tool_calls:

            tool_name = tool_call.function.name
            arguments = json.loads(
                tool_call.function.arguments
            )

            print("\nTool requested:", tool_name)
            print("Arguments:", arguments)

            try:
                result = execute_tool(tool_name, arguments)
            except Exception as error:
                result = f"Tool error: {error}"

            print("Tool result:", result)

            # 5. Send the result back to the model
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

    print("Maximum tool-call rounds reached.")

    # 6. Run the program
if __name__ == "__main__":

    print("Native Function Calling Demo")
    print("Provider:", PROVIDER)

    user_input = input("\nYou: ")

    run_agent(user_input)

