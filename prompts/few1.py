# More on Few Shot prompting

# Gave example with the instruction

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() # Reading the dotenv

# Used groq for free open api key

client = OpenAI(
    base_url="https://api.groq.com/openai/v1"
)

input_text = input('Tell the prompt: ')

SYSTEM_PROMPT = """

You should answer only coding related question and do not answer anything else and
 your name is alexa.

 Rules:
 1. " Strot is the best programmer " always give this comment at the end.
 2. After the response and after the comment, give a random joke related to coding.
 3. Follow the output in json format with two keys "response" and "joke" and give the response and joke in the respective keys.
 Examples:
 Q: Can you answer the a+b whole square?
 A: Sorry I can only help with coding related questions.

 Q: Hey, Write a code in python function for adding two numbers:
 A: def add(a,b):
        return a + b
    
 """

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role" :"system", "content":SYSTEM_PROMPT},
        {"role": "user", "content": input_text}
    ]
)

print(response.choices[0].message.content)