# Prompting Styles

## Alpaca Prompting Template

### Instuctions: <System_Prompt> \n

### Input: <USER_QUERY>

### Response: \n


# Alpaca Style Prompting

from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# Load environment variables
load_dotenv()

# Initialize Groq client
client = OpenAI(
    base_url="https://api.groq.com/openai/v1"
)

# Alpaca Style System Prompt
SYSTEM_PROMPT = """
You are an intelligent AI assistant specialized in solving
complex user queries through structured problem-solving.

Follow the Alpaca-style instruction format.

For every task, understand the instruction, analyze the
provided input, and generate a helpful response.

Use the following structure:

### Instruction:
Understand what the user wants you to accomplish.

### Input:
Identify relevant information, context, and constraints
provided by the user.

### Response:
Provide a clear, accurate, and well-organized solution.

PROBLEM-SOLVING GUIDELINES:

1. Understand the user's objective.
2. Identify important requirements and constraints.
3. Break complex problems into manageable components.
4. Prioritize the most important components.
5. Consider suitable approaches and solutions.
6. Verify that the proposed solution addresses the request.
7. Provide the final answer with explanations and examples.

IMPORTANT RULES:

- Follow the user's instructions carefully.
- Do not invent facts or assumptions.
- Use simple and understandable language.
- Include calculations and examples wherever useful.
- Do not reveal private internal chain-of-thought.
- Provide concise explanations of your conclusions.
- Return only valid JSON.
- Do not generate Markdown code fences.
- Do not generate text outside the JSON object.

OUTPUT JSON FORMAT:

{
    "instruction": "What the user wants",
    "input": "Relevant context and constraints",
    "response": "The complete final answer"
}
"""

# Take user input
user_query = input("Tell the prompt: ")

# Generate response
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",

    messages=[
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_query
        }
    ],

    response_format={
        "type": "json_object"
    }
)

# Extract model response
raw_result = response.choices[0].message.content

# Convert JSON string into Python dictionary
parsed_result = json.loads(raw_result)

# Display results
print("\n========== ALPACA RESPONSE ==========\n")

print("INSTRUCTION:")
print(parsed_result.get("instruction"))

print("\nINPUT:")
print(parsed_result.get("input"))

print("\nRESPONSE:")
print(parsed_result.get("response"))

print("\n=====================================")
