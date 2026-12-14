# Zero Shot programming

from openai import OpenAI
from dotenv import load_dotenv

load_dotenv() # Reading the dotenv

# Used groq for free open api key

client = OpenAI(
    base_url="https://api.groq.com/openai/v1"
)

input_text = input('Tell the prompt: ')

# Zero Shot programming means giving the instruction diectly without any examples.
SYSTEM_PROMPT = "You should answer only coding related question and do not answer anything else and your name is alexa."

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role" :"system", "content":SYSTEM_PROMPT},
        {"role": "user", "content": input_text}
    ]
)

print(response.choices[0].message.content)