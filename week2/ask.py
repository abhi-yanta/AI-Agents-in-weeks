import sys      #sys.argv contains command-line arguments. like[ python fibo.py 5]
import time     #used to measure how long the Gemini API request takes.
from dotenv import load_dotenv      #This function reads variables from a .env file and adds them to the environment.    
from google import genai        #genai.Client() is used to communicate with Gemini.
from google.genai import types      #types.GenerateContentConfig configures how Gemini generates responses.



load_dotenv()       #Looks for a .env file in the project and loads its variables.

MODEL = "gemini-3.5-flash-lite"


def ask_gemini(question):
    client = genai.Client()     #initializes a client to communicate with the Gemini API.

    start_time = time.perf_counter()        #Records the starting time with high-resolution precision.
                                            #time.perf_counter() is intended for measuring elapsed durations.
    response = client.models.generate_content(      #Sending a request to the Gemini API to generate content based on the provided question.
    model=MODEL,        #arguments 
    contents=question,
    config=types.GenerateContentConfig(
        temperature=0.2
    )
)

    elapsed = time.perf_counter() - start_time

    print("\nGemini:", response.text)
    print(f"\nTime taken: {elapsed:.2f} seconds")

    usage = response.usage_metadata

    if usage:
        print(f"Input tokens: {usage.prompt_token_count}")
        print(f"Output tokens: {usage.candidates_token_count}")


if __name__ == "__main__":      #This block runs only when the file is executed directly.  It does not run merely when the file is imported:
    if len(sys.argv) < 2:
        print('Usage: uv run python week2/ask.py "Your question"')
    else:
        question = " ".join(sys.argv[1:])       #Combines every argument after the script name into one question.
        ask_gemini(question)



       
       
# Changing temperature from 0.2 to 2 makes Gemini’s responses much more varied and less predictable.

# At 0.2, answers tend to be more consistent and focused.
# At 2, Gemini is more likely to choose unexpected wording or examples. Repeating the same prompt may produce noticeably different answers.
# A higher temperature doesn’t automatically make the answer better, more detailed, or more accurate—it mainly increases variation. 
# For “Explain AI in simple terms,” 2 might give a more creative explanation, but it could also be less clear or reliable.