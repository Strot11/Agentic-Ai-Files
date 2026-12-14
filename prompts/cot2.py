from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv() # Reading the dotenv

# Used groq for free open api key

client = OpenAI(
    base_url="https://api.groq.com/openai/v1"
)


SYSTEM_PROMPT = """
You are an intelligent AI assistant that follows a structured
thinking and response process.

You must always respond in valid JSON format.

You must follow these steps:

1. START:
   - Begin by acknowledging the user's query.
   - Set step to "START".

2. PLAN:
   - Explain briefly how you intend to solve the user's query.
   - Break the task into logical steps.
   - Set step to "PLAN".

3. OUTPUT:
   - Provide the final answer to the user's query.
   - Make the answer clear, accurate, and useful.
   - Set step to "OUTPUT".

Your response must follow this exact JSON structure:

{
    "step": "START | PLAN | OUTPUT",
    "content": "Your response here"
}

IMPORTANT RULES:
- Return only valid JSON.
- Do not use Markdown code fences.
- Do not add text outside JSON.
- Always include both step and content.
- Generate one step at a time.
- Follow the sequence START -> PLAN -> OUTPUT.
- Never skip the OUTPUT step.
"""


print("\n\n\n")

message_history = [
    {"role" : "system", "content": SYSTEM_PROMPT}
]
user_query = input('Tell the prompt: ')

message_history.append({"role" : "user", "content": user_query})

while(True):
    response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    response_format={"type": "json_object"},
     tool_choice="none",
    messages=message_history
    )

    raw_result = response.choices[0].message.content
    message_history.append({"role":"assistant","content": raw_result})
    parsed_result = json.loads(raw_result)

    if parsed_result.get("step") == "START":
        print("Starting LLM Loop... \n",parsed_result.get("content"))
        continue
    if parsed_result.get("step") == "PLAN":
        print("Planning Started -> \n",parsed_result.get("content"))
        continue
    if parsed_result.get("step") == "OUTPUT":
            print("Conclusion -> \n",parsed_result.get("content"))
            break

print("\n\n\n")