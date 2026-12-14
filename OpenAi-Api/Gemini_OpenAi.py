import os

from openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv() # Reading the dotenv

# Used gemini for free open api key
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

print("Starting the Gemini Mini Model...")

input_text = input('Tell the prompt: ')

print("prompt given")

response = client.chat.completions.create(
    model="gemini-3.8-flash",
    messages=[
        {"role": "user", "content": input_text}
    ]
)

print("Response received")

print(response.choices[0].message.content)