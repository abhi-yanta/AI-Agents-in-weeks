
# Prompt Lab - 2026-12-14 10:56:49.447783

## 1. Vague vs Specific

**Task:** Explain Artificial Intelligence.

### Prompt A

Explain AI.

Task: Explain Artificial Intelligence.

### Output A

At its simplest, **Artificial Intelligence (AI)** refers to the development of computer systems that can perform tasks that typically require human intelligence. 

Instead of just following strict, pre-written rules (like a traditional computer program), AI systems can learn from data, recognize patterns, make decisions, and solve problems on their own.

Here is a breakdown of how AI works, the different types, and where you encounter it every day.

---

### 1. How Does AI Work?
Traditional software is given an input and a set of rules to produce an output (e.g., *If the user clicks X, open window Y*). 

AI, particularly **Machine Learning (ML)**, works in reverse. You give the computer vast amounts of data and the desired output, and the computer figures out the rules itself. 
* **Example:** Instead of programming a computer to recognize every possible cat picture by writing rules about whiskers and tails, you feed the AI millions of cat photos. The AI analyzes them, learns the patterns of what makes a "cat," and can then successfully identify a cat in a brand-new photo.

### 2. The Main Branches of AI
AI is a broad umbrella term that includes several specialized fields:
* **Machine Learning (ML):** Systems that improve their performance on a task over time by learning from data.
* **Deep Learning:** A more advanced subset of machine learning inspired by the human brain. It uses multi-layered "neural networks" to process complex data like images, speech, and large amounts of text.
* **Natural Language Processing (NLP):** Allows computers to understand, interpret, and generate human language (e.g., ChatGPT, Google Translate, Siri).
* **Computer Vision:** Enables computers to "see" and interpret visual information from the world (e.g., facial recognition, self-driving cars).

### 3. Types of AI (By Capability)
* **Narrow AI (Weak AI):** This is the only type of AI that currently exists. It is designed to perform a **single, specific task** exceptionally well (e.g., playing chess, recommending movies on Netflix, or diagnosing diseases). It cannot think outside its programmed domain.
* **General AI (Strong AI):** A theoretical future AI that would possess human-level intelligence across *all* domains. It could reason, plan, and learn anything a human can. (This currently only exists in science fiction).

### 4. Where Do We Use AI Every Day?
You likely interact with AI dozens of times a day without realizing it:
* **Recommendation Algorithms:** Netflix, Spotify, and TikTok analyzing your viewing habits to suggest what you will like next.
* **Navigation:** Google Maps or Waze predicting traffic patterns and finding the fastest route in real-time.
* **Virtual Assistants:** Siri, Alexa, and Google Assistant processing your voice commands.
* **Fraud Detection:** Banks analyzing your credit card spending habits in milliseconds to flag suspicious transactions.
* **Generative AI:** Tools like ChatGPT (writing text) and Midjourney (creating images) that can generate brand-new content based on a simple text prompt.

### Summary
Artificial Intelligence is essentially giving machines the ability to **learn, reason, and adapt**. While it doesn’t possess human consciousness, emotions, or common sense, its ability to process massive amounts of data at lightning speed makes it one of the most powerful and transformative technologies in human history.

### Prompt B

Explain Artificial Intelligence to a beginner.
Use simple English, give 2 real-world examples,
and keep the answer under 100 words.

Task: Explain Artificial Intelligence.

### Output B

Artificial Intelligence (AI) is like giving a computer a human-like brain. Instead of just following strict rules, AI learns from data, recognizes patterns, and makes decisions on its own. 

**2 Real-World Examples:**
1. **Streaming Recommendations:** Netflix and YouTube use AI to study what you watch and suggest shows you will like.
2. **GPS Navigation:** Google Maps uses AI to predict traffic jams and find you the fastest route home. 

In short, AI helps machines think, learn, and solve problems like humans do!

---

## 2. No Examples vs Few-Shot Examples

**Task:** Classify the sentiment of: 'The food was delicious.'

### Prompt A

Classify the sentiment of this review.

Task: Classify the sentiment of: 'The food was delicious.'

### Output A

**Sentiment:** Positive

### Prompt B

Classify the sentiment as Positive, Negative or Neutral.

Examples:
Review: The service was excellent.
Sentiment: Positive

Review: The product was terrible.
Sentiment: Negative

Now classify:
Review: The food was delicious.

Task: Classify the sentiment of: 'The food was delicious.'

### Output B

Sentiment: Positive

---

## 3. No Format vs JSON Format

**Task:** Extract name, age and city from: Abhi is 21 years old and lives in Delhi.

### Prompt A

Extract the name, age and city from this sentence.

Task: Extract name, age and city from: Abhi is 21 years old and lives in Delhi.

### Output A

Based on the sentence provided, here is the extracted information:

* **Name:** Abhi
* **Age:** 21
* **City:** Delhi

### Prompt B

Extract the name, age and city.
Return ONLY valid JSON in this format:
{
    "name": "",
    "age": 0,
    "city": ""
}

Task: Extract name, age and city from: Abhi is 21 years old and lives in Delhi.

### Output B

{
    "name": "Abhi",
    "age": 21,
    "city": "Delhi"
}

---

## 4. No Role vs Role

**Task:** Create a beginner Python learning plan.

### Prompt A

Create a Python learning plan.

Task: Create a beginner Python learning plan.

### Output A

Here is a comprehensive, beginner-friendly **4-Week Python Learning Plan**. 

This plan assumes **zero prior coding experience** and requires about 5 to 7 hours of study per week (roughly 1 hour a day).

---

### **Preparation: Before You Start**
1. **Download Python:** Install the latest version of Python from [python.org](https://www.python.org/).
2. **Choose a Code Editor:** Download **VS Code** (Visual Studio Code) or **PyCharm Community Edition**. These are free tools where you will write your code.

---

### **Week 1: The Basics (Syntax, Variables, and Data Types)**
*Goal: Understand how Python stores and manipulates basic information.*

* **Day 1: Introduction & "Hello, World!"**
  * Installing Python and your code editor.
  * Writing your first program (`print("Hello, World!")`).
  * Understanding comments (`#`).
* **Day 2: Variables and Assignment**
  * What is a variable? (Think of it as a labeled box).
  * Storing data and naming rules.
* **Day 3: Numbers and Math Operations**
  * Integers (`int`) and Decimals/Floats (`float`).
  * Basic math (`+`, `-`, `*`, `/`, `**` for exponents).
* **Day 4: Strings (Text)**
  * Creating strings with quotes.
  * String concatenation (joining text) and basic methods (`.upper()`, `.lower()`, `.len()`).
* **Day 5: User Input and Type Conversion**
  * Using the `input()` function.
  * Converting data types (e.g., changing a string number to an integer using `int()`).
* **Days 6–7: Mini-Project #1**
  * **Project:** *Tip Calculator*. Build a program that asks for the total bill, the tip percentage, and calculates how much each person owes.

---

### **Week 2: Control Flow (Making Decisions and Repeating)**
*Goal: Teach your program how to make choices and automate repetitive tasks.*

* **Day 8: Booleans and Comparison Operators**
  * `True` and `False` values.
  * Operators: `==`, `!=`, `>`, `<`, `>=`, `<=`.
* **Day 9: Conditional Statements (`if`, `elif`, `else`)**
  * Making decisions in code based on conditions.
* **Day 10: Logical Operators**
  * Combining conditions using `and`, `or`, and `not`.
* **Day 11: While Loops**
  * Repeating code as long as a condition is true.
  * Avoiding infinite loops!
* **Day 12: For Loops**
  * Repeating code a specific number of times using `range()`.
* **Days 13–14: Mini-Project #2**
  * **Project:** *Guess the Number Game*. The computer picks a random number, and the user has to guess it, with the program giving "Too high" or "Too low" hints.

---

### **Week 3: Data Structures (Organizing Data)**
*Goal: Learn how to store collections of data.*

* **Day 15: Lists**
  * Creating lists, accessing items by index, and modifying lists.
  * Useful list methods (`.append()`, `.remove()`, `.sort()`).
* **Day 16: For Loops with Lists**
  * Iterating through items in a list.
* **Day 17: Dictionaries**
  * Storing data in Key-Value pairs (like a real dictionary or a contact list).
  * Accessing and updating dictionary values.
* **Day 18: Tuples and Sets**
  * Understanding immutable data (tuples) and unique collections (sets).
* **Days 19–20: Mini-Project #3**
  * **Project:** *To-Do List Application*. A command-line app where users can add tasks, view tasks, and delete tasks.

---

### **Week 4: Functions and Error Handling**
*Goal: Write reusable code and handle mistakes gracefully.*

* **Day 21: Functions (Basics)**
  * Defining functions using `def`.
  * Using parameters and arguments.
* **Day 22: Functions (Return Values)**
  * Returning data out of functions vs. just printing it.
* **Day 23: Scope**
  * Understanding Local vs. Global variables.
* **Day 24: Error Handling (`try` and `except`)**
  * Preventing your program from crashing when users make mistakes (e.g., typing letters instead of numbers).
* **Days 25–28: Capstone Project**
  * **Project:** *Rock, Paper, Scissors Game* (with a score tracker) OR a *Simple Quiz Game* that reads questions from a dictionary.

---

### **Next Steps After Week 4:**
Once you complete this plan, you are ready to move on to:
1. **Object-Oriented Programming (OOP):** Learn about Classes and Objects.
2. **Working with Files:** Learn how to read and write `.txt` and `.csv` files using Python.
3. **Choose a Path:** 
   * Web Development (Flask/Django)
   * Data Science/AI (Pandas, NumPy, Scikit-Learn)
   * Automation/Scripting (Web scraping with Beautiful Soup)

### **Recommended Free Resources:**
* **YouTube:** *Programming with Mosh*, *Corey Schafer*, or *freeCodeCamp.org* (search for "Python for Beginners").
* **Practice:** [HackerRank](https://www.hackerrank.com/) or [LeetCode](https://leetcode.com/) (start with "Easy" problems).

### Prompt B

You are an experienced Python mentor.
Create a beginner-friendly 7-day Python
learning plan with daily topics and exercises.

Task: Create a beginner Python learning plan.

### Output B

Welcome to Python! As your mentor, I’ve designed this 7-day crash course to take you from absolute zero to writing your own functional scripts. 

We will focus on the fundamentals—the building blocks you need before moving on to data science, web development, or automation.

---

### **Day 1: Hello Python! (Variables & Data Types)**
*   **Goal:** Understand how Python stores and processes basic information.
*   **Topics:**
    *   Installing Python & using IDLE or VS Code.
    *   The `print()` function.
    *   Variables (containers for data).
    *   Basic data types: Strings (text), Integers (whole numbers), Floats (decimals), and Booleans (`True`/`False`).
*   **Mentor’s Exercise:** 
    Create a script called `bio.py`. Define variables for your name, age, height, and whether you like coding (`True`/`False`). Then, use `print()` to output a neat sentence combining all of them.

---

### **Day 2: Making Decisions (Conditionals)**
*   **Goal:** Teach your program how to make choices based on data.
*   **Topics:**
    *   Comparison operators (`>`, `<`, `==`, `!=`).
    *   Logical operators (`and`, `or`, `not`).
    *   Control flow: `if`, `elif`, and `else`.
*   **Mentor’s Exercise:**
    Write a "Movie Ticket Price Calculator." Ask the user for their age using `input()`. If they are under 12, the ticket is $5. If they are between 12 and 60, it's $10. If they are over 60, it's $7. (*Hint: Remember to convert `input()` to an integer using `int()`!*)

---

### **Day 3: Doing Things Repeatedly (Loops)**
*   **Goal:** Automate repetitive tasks using loops.
*   **Topics:**
    *   `while` loops (repeating while a condition is true).
    *   `for` loops (iterating over a sequence).
    *   The `range()` function.
*   **Mentor’s Exercise:**
    Write a countdown timer using a `for` loop that counts down from 10 to 1, and then prints "Blast off! 🚀". Then, try doing the same thing with a `while` loop.

---

### **Day 4: Organizing Data (Lists & Dictionaries)**
*   **Goal:** Store collections of data instead of just single values.
*   **Topics:**
    *   Lists (ordered, changeable collections: `[1, 2, 3]`).
    *   List methods (`.append()`, `.pop()`, indexing).
    *   Dictionaries (key-value pairs: `{"name": "Alice", "age": 25}`).
*   **Mentor’s Exercise:**
    Create a shopping list program. Make an empty list, add three items to it using `.append()`, print the list, and then write a `for` loop to print each item individually with a bullet point.

---

### **Day 5: Reusing Code (Functions)**
*   **Goal:** Write clean, modular code using functions.
*   **Topics:**
    *   Defining functions with `def`.
    *   Parameters and arguments (passing data *into* functions).
    *   The `return` statement (sending data *out* of functions).
*   **Mentor’s Exercise:**
    Write a function called `calculate_area(length, width)` that calculates and returns the area of a rectangle. Test your function by calling it three times with different numbers and printing the results.

---

### **Day 6: Handling Mistakes (Errors & Debugging)**
*   **Goal:** Learn how to read error messages and prevent your program from crashing.
*   **Topics:**
    *   Common errors (`SyntaxError`, `TypeError`, `ValueError`).
    *   Using `try` and `except` blocks to handle exceptions gracefully.
*   **Mentor’s Exercise:**
    Take your Day 2 Age Calculator. Wrap the user input conversion in a `try-except` block. If the user types "twenty" instead of `20`, instead of crashing, print a friendly error message like: *"Oops! Please enter a valid number."*

---

### **Day 7: Capstone Project (Build a Guessing Game!)**
*   **Goal:** Combine everything you’ve learned this week into one mini-application.
*   **Topics:**
    *   Importing modules (specifically the `random` module).
    *   Combining loops, conditionals, and variables.
*   **Mentor’s Capstone Exercise:**
    Build a **Number Guessing Game**:
    1. The computer picks a secret random number between 1 and 10. (Look up `import random` and `random.randint(1, 10)`).
    2. Use a `while` loop to let the user keep guessing until they get it right.
    3. Inside the loop, use `if/elif/else` to tell them if their guess is too high, too low, or correct.
    4. Keep track of how many attempts it took them!

---

### **Mentor’s Final Advice for the Week:**
*   **Don't just read code; write it.** Typing the code out by hand helps build muscle memory.
*   **Embrace errors.** Errors aren’t failures; they are clues that help you fix your code. 
*   **Google is your best friend.** Every programmer searches for syntax errors daily.

Good luck, and happy coding! Let me know if you get stuck on any of the exercises.

---

## 5. No Steps vs Step-by-Step Explanation

**Task:** A notebook costs Rs. 40. What is the cost of 5 notebooks?

### Prompt A

Calculate the cost of 5 notebooks if one costs Rs. 40.

Task: A notebook costs Rs. 40. What is the cost of 5 notebooks?

### Output A

To find the cost of 5 notebooks, multiply the cost of one notebook by the total number of notebooks:

$$\text{Cost} = 5 \times \text{Rs. } 40$$
$$\text{Cost} = \text{Rs. } 200$$

The cost of 5 notebooks is **Rs. 200**.

### Prompt B

Solve this step by step.
Show the calculation clearly and explain
the final answer in simple language.

Task: A notebook costs Rs. 40. What is the cost of 5 notebooks?

### Output B

Here is the step-by-step solution:

### **Step 1: Identify what is given**
* The cost of **1 notebook** = Rs. 40
* The number of notebooks we want to buy = **5**

### **Step 2: Decide the operation**
To find the total cost of multiple items when you know the cost of one item, you need to use **multiplication**. 
*(Cost of one notebook $\times$ Total number of notebooks)*

### **Step 3: Perform the calculation**
$$\text{Total Cost} = 40 \times 5$$

* $4 \times 5 = 20$
* Add the zero back: $40 \times 5 = 200$

$$\text{Total Cost} = \text{Rs. } 200$$

---

### **Final Answer Explained in Simple Language:**
If one notebook costs Rs. 40, and you want to buy 5 of them, you just need to add Rs. 40 five times (or multiply 40 by 5). This gives you a total of **Rs. 200**.

---
