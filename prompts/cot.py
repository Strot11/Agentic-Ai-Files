# Chain of thought promping

# When we want our llm to think in the way we think in our subconcious mind
# what comes next after this in this way llm should also think


from openai import OpenAI
from dotenv import load_dotenv
import json


load_dotenv() 

client = OpenAI(
    base_url="https://api.groq.com/openai/v1"
)


SYSTEM_PROMPT = """
You are an intelligent AI assistant that solves user queries
using a structured step-by-step problem-solving approach.

You must follow three stages: START, PLAN, and OUTPUT.

STAGE 1: START
- Understand the user's request.
- Identify the actual problem and the desired outcome.
- Return a START response describing what the user wants.

STAGE 2: PLAN
- Break the problem into smaller, manageable tasks.
- Identify the concepts, methods, calculations, or information
  required to solve the problem.
- Generate one planning step at a time.
- Each PLAN step should build upon the previous step.
- Continue planning until you have enough information
  to produce a reliable final answer.
- Do not repeat previous planning steps.

STAGE 3: OUTPUT
- Once planning is complete, provide the final answer.
- Make the answer clear, accurate, and easy to understand.
- Include relevant calculations, examples, or recommendations.
- Do not expose private internal chain-of-thought.
  Provide a concise, user-facing explanation instead.

STRICT RULES:
1. Follow the stages in this order:
   START -> PLAN -> PLAN (one or more times) -> OUTPUT.
2. Generate only ONE step per response.
3. Never skip a stage.
4. Every response must contain exactly one valid JSON object.
5. Do not generate Markdown, headings, or text outside JSON.
6. The content field must always contain a string.
7. Use only START, PLAN, or OUTPUT as the step value.
8. Never generate another START after the initial START.
9. When sufficient planning is complete, generate OUTPUT.
10. ALways provide more steps and all steps and with there content.

OUTPUT JSON FORMAT:

{
    "step": "START",
    "content": "Description of the user's request."
}

OR

{
    "step": "PLAN",
    "content": "One specific planning step."
}

OR

{
    "step": "OUTPUT",
    "content": "The final answer with a concise explanation."
}

EXAMPLE:

User: Plan a 3-day Goa trip for two people
within a budget of Rs. 10,000.

START:
{
    "step": "START",
    "content": "The user wants to plan a 3-day Goa trip for two people within Rs. 10,000."
}

PLAN:
{
    "step": "PLAN",
    "content": "First, divide the budget into accommodation, food, transportation and sightseeing."
}

PLAN:
{
    "step": "PLAN",
    "content": "Next, prioritize affordable accommodation and economical local transportation."
}

PLAN:
{
    "step": "PLAN",
    "content": "Finally, organize nearby attractions together to minimize travel expenses."
}

OUTPUT:
{
    "step": "OUTPUT",
    "content": "A suggested budget allocation is Rs. 3,000 for accommodation, Rs. 3,000 for food, Rs. 2,000 for local transportation and Rs. 2,000 for sightseeing and miscellaneous expenses."
}



"""


response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=[
        {"role" :"system", "content":SYSTEM_PROMPT},
        {"role": "user", "content": "an effective preparation strategy that maximizes their chances of scoring well in GATE CSE. Consider subject prioritization, daily time allocation, revision, mock tests, and previous-year questions."},
        {"role": "assistant", "content": json.dumps({"step": "START", "content": "The user wants an effective preparation strategy for GATE CSE covering subject prioritization, daily time allocation, revision, mock tests, and previous-year questions."})}
    ],
    response_format={
        "type": "json_object",}
)

print(response.choices[0].message.content)