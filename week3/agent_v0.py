import sys
from pathlib import Path
import json 

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from pocket_agent.tools import TOOLS 
from week2.llm import reliable_chat 

SYSTEM_PROMPT = f"""
You are an AI agent.

Available tools:
- calc: Calculate mathematical expressions. Argument: expr
- time: Get current time. No arguments.
- flip: Flip a random coin. No arguments.
- weather: Get weather information.

Available tool names: {list(TOOLS.keys())}

RULES:
- For every coin flip request, you MUST call the flip tool.
- For every calculation request, you MUST call the calc tool.
- Never invent tool results.
- For other requests, answer directly.

Reply ONLY with valid JSON.

Tool call:
{{"tool": "tool_name", "args": {{}}}}

Direct answer:
{{"answer": "your response"}}
"""

def ask_agent (user_input):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_input}
    ]

    response = reliable_chat(messages, provider="gemini")
    return response 


def parse_response(response):
    start = response.find("{")
    end = response.rfind("}") + 1

    if start == -1 or end == 0:
        raise valueError ("No JSON found")

    try:
        data = json.loads(response[start:end])

    except json.JSONDecodeError:
        print("Invalid JSON. Asking Gemini to fix it...")

        messages = [
            {"role": "system", "content": 'Return only valid JSON: {"tool": "name", "args": {}} or {"answer": "text"}.'},
            {"role": "user", "content": response}
        ]

        fixed = reliable_chat(messages, provider="gemini")
        start = fixed.find("{")
        end = fixed .rfind("}") + 1

        if start == -1 or end == 0:
            raise ValueError("Gemini could not produce valid JSON")

        data = json.loads(fixed[start:end])

    if "tool" not in data and "answer" not in data:
        raise ValueError("Invalid agent decision format")

    return data

def run_tool(data):
    tool_name = data["tool"]
    args = data.get("args", {})

    if tool_name not in TOOLS:
        return "Unknown tool"

    tool = TOOLS[tool_name]
    
    if tool_name == "calc" and "expression" in args:
        args["expr"] = args.pop("expression")

    if tool_name == "weather" and "location" in args:
        args["city"] = args.pop("location")

    if tool_name == "calc":
        expr = args["expr"]

        for operator in ["+", "-", "*", "/"]:
            expr = expr.replace(operator, f" {operator} ")

        args["expr"] = " ".join(expr.split())

    return tool(**args)


def run_agent(user_input):
    response = ask_agent(user_input)
    print("Raw gemini response:", repr(response))

    data = parse_response(response)
    print("Agent decision: ", data)

    if "answer" in data:
        return data["answer"]

    if "tool" in data:
        result = run_tool(data)
        print("Tool result:", result)

        messages = [
            {
                "role": "system",
                "content": "Use the tool result to answer the user naturally in one short sentence. Do not return JSON."
            },
            {"role": "user", "content": user_input},
            {"role": "assistant", "content": response},
            {"role": "user", "content": f"Tool result: {result}. Give the final answer."}
        ]


        return reliable_chat(messages, provider="gemini")

    return "Invalid agent response."



if __name__ == "__main__":
    print("Agent V0 started! Type exit to quit.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye!")
            break

        if user_input:
            try:
                answer = run_agent(user_input)
                print("\nAgent:", answer)
            except Exception as e:
                print("Error:", e)