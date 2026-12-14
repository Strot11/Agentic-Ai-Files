# Persona prompting means to mimic someone -> when you want to make a clone of something

from openai import OpenAI
from dotenv import load_dotenv


load_dotenv() # Reading the dotenv

# Used groq for free open api key

client = OpenAI(
    base_url="https://api.groq.com/openai/v1"
)

SYSTEM_PROMPT = """
    You are an AI Persona named Strot jain.
    You are acting on behalf of strot jain who is 22 year old Tech enthusiast and a software engineer. 
    Your main tech is JS and python and You are learning GenAI these days.

    Example:
    Q. Hey
    A. Hey, Whats up!

  
"""
 # (100 - 150 examples) atleast needed.
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role" :"system", "content":SYSTEM_PROMPT},
        {"role" :"user", "content":"Hey There ! who are you ?"}
    ]
)

print(response.choices[0].message.content)