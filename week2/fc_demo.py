"""Native function calling with Gemini and Groq through week2.llm."""

import argparse
import ast
import json
import operator
import time

from llm import chat


TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Return the demo weather for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "City name"}},
                "required": ["city"],
                "additionalProperties": False,
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a basic arithmetic expression.",
            "parameters": {
                "type": "object",
                "properties": {"expression": {"type": "string", "description": "Arithmetic expression"}},
                "required": ["expression"],
                "additionalProperties": False,
            },
        },
    },
]

WEATHER = {
    "london": "London demo weather: 15°C and cloudy (sample data).",
    "tokyo": "Tokyo demo weather: 18°C and clear (sample data).",
    "new york": "New York demo weather: 22°C and sunny (sample data).",
}
OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculator(expression):
    """Evaluate arithmetic only; never execute arbitrary Python."""
    def visit(node):
        if isinstance(node, ast.Expression):
            return visit(node.body)
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](visit(node.left), visit(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in OPS:
            return OPS[type(node.op)](visit(node.operand))
        raise ValueError("Only basic arithmetic is allowed")

    return visit(ast.parse(expression, mode="eval"))


def get_weather(city):
    return WEATHER.get(city.strip().lower(), f"No demo weather available for {city}.")


FUNCTIONS = {"get_weather": get_weather, "calculator": calculator}


def run_round_trip(provider, prompt, verbose=True):
    messages = [{"role": "user", "content": prompt}]
    if verbose:
        print(f"\n[{provider}] starting messages:")
        print(json.dumps(messages, indent=2))

    response = chat(messages, provider=provider, tools=TOOLS, tool_choice="auto")
    assistant = response.choices[0].message
    messages.append(assistant.model_dump(exclude_none=True))
    if verbose:
        print("\nAssistant tool request:")
        print(json.dumps(messages[-1], indent=2, default=str))

    if not assistant.tool_calls:
        raise RuntimeError("Model replied without a tool call")

    for call in assistant.tool_calls:
        name = call.function.name
        if name not in FUNCTIONS:
            raise ValueError(f"Unknown tool requested: {name}")
        args = json.loads(call.function.arguments)
        result = FUNCTIONS[name](**args)
        messages.append({
            "role": "tool",
            "tool_call_id": call.id,
            "name": name,
            "content": str(result),
        })
        if verbose:
            print(f"\nRan {name}({args}) -> {result}")
            print("Messages after tool result:")
            print(json.dumps(messages, indent=2, default=str))

    final = chat(messages, provider=provider, tools=TOOLS, tool_choice="auto")
    final_message = final.choices[0].message
    messages.append(final_message.model_dump(exclude_none=True))
    if verbose:
        print("\nFinal protocol messages:")
        print(json.dumps(messages, indent=2, default=str))
        print(f"\nFinal answer: {final_message.content}")
    return final_message.content


def compare(provider, runs, prompt):
    successes = 0
    for i in range(1, runs + 1):
        started = time.perf_counter()
        try:
            answer = run_round_trip(provider, prompt, verbose=False)
            successes += 1
            print(f"{provider} run {i}/{runs}: tool round trip succeeded ({time.perf_counter() - started:.1f}s); {answer}")
        except Exception as exc:
            print(f"{provider} run {i}/{runs}: failed ({type(exc).__name__}: {exc})")
    print(f"{provider}: {successes}/{runs} successful tool round trips")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--provider", choices=("gemini", "groq", "ollama"), help="Run one verbose round trip")
    parser.add_argument("--compare", action="store_true", help="Run 10 quiet protocol checks on both providers")
    parser.add_argument("--runs", type=int, default=10, help="Runs per provider in comparison mode")
    parser.add_argument("--prompt", default="What is the weather in London, and what is 19 * 23? Use both tools.")
    args = parser.parse_args()
    if args.compare:
        for provider in ("gemini", "groq"):
            compare(provider, args.runs, args.prompt)
    else:
        run_round_trip(args.provider or "gemini", args.prompt)


if __name__ == "__main__":
    main()
