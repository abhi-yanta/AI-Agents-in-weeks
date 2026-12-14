
import textwrap
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.5-flash-lite"
client = genai.Client()

# Five prompt engineering experiments
experiments = [

    {
        "title": "1. Vague vs Specific",
        "task": "Explain Artificial Intelligence.",
        "A": "Explain AI.",
        "B": """Explain Artificial Intelligence to a beginner.
Use simple English, give 2 real-world examples,
and keep the answer under 100 words."""
    },

    {
        "title": "2. No Examples vs Few-Shot Examples",
        "task": "Classify the sentiment of: 'The food was delicious.'",
        "A": "Classify the sentiment of this review.",
        "B": """Classify the sentiment as Positive, Negative or Neutral.

Examples:
Review: The service was excellent.
Sentiment: Positive

Review: The product was terrible.
Sentiment: Negative

Now classify:
Review: The food was delicious."""
    },

    {
        "title": "3. No Format vs JSON Format",
        "task": "Extract name, age and city from: Abhi is 21 years old and lives in Delhi.",
        "A": "Extract the name, age and city from this sentence.",
        "B": """Extract the name, age and city.
Return ONLY valid JSON in this format:
{
    "name": "",
    "age": 0,
    "city": ""
}"""
    },

    {
        "title": "4. No Role vs Role",
        "task": "Create a beginner Python learning plan.",
        "A": "Create a Python learning plan.",
        "B": """You are an experienced Python mentor.
Create a beginner-friendly 7-day Python
learning plan with daily topics and exercises."""
    },

    {
        "title": "5. No Steps vs Step-by-Step Explanation",
        "task": "A notebook costs Rs. 40. What is the cost of 5 notebooks?",
        "A": "Calculate the cost of 5 notebooks if one costs Rs. 40.",
        "B": """Solve this step by step.
Show the calculation clearly and explain
the final answer in simple language."""
    }
]


def get_response(prompt):

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2
        )
    )

    return response.text or "(No text returned)"


def print_side_by_side(output_a, output_b):

    width = 45

    left = textwrap.wrap(output_a, width=width) or [""]
    right = textwrap.wrap(output_b, width=width) or [""]

    print("\n" + "PROMPT A".ljust(width + 4) + "PROMPT B")
    print("-" * (width * 2 + 4))

    for i in range(max(len(left), len(right))):
        a = left[i] if i < len(left) else ""
        b = right[i] if i < len(right) else ""

        print(a.ljust(width + 4) + b)


def main():

    report = []

    print("\nPROMPT ENGINEERING LAB")
    print("=" * 95)

    for experiment in experiments:

        print(f"\n{experiment['title']}")
        print("-" * 95)

        print("\nTask:", experiment["task"])

        prompt_a = experiment["A"] + "\n\nTask: " + experiment["task"]
        prompt_b = experiment["B"] + "\n\nTask: " + experiment["task"]

        try:
            print("\nRunning Prompt A...")
            output_a = get_response(prompt_a)

            print("Running Prompt B...")
            output_b = get_response(prompt_b)

            print("\nCOMPARISON:")
            print_side_by_side(output_a, output_b)

            report.append(f"""
## {experiment['title']}

**Task:** {experiment['task']}

### Prompt A

{prompt_a}

### Output A

{output_a}

### Prompt B

{prompt_b}

### Output B

{output_b}

---
""")

        except Exception as error:
            print("Error:", error)

    # Save all experiments and outputs
    with open("prompts.md", "a", encoding="utf-8") as file:

        file.write(f"\n# Prompt Lab - {datetime.now()}\n")
        file.writelines(report)

    print("\nAll experiments completed!")
    print("Results saved in prompts.md")

if __name__ == "__main__":
    main()
