from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)

def create_research_plan(topic: str):
    prom = f"""
You are an AI research planner.

Break the following topic into 5 specific research questions.

Topic: {topic}

Return the questions as a numbered list.
"""
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are an expert research planner."},
            {"role": "user", "content": prom}
        ]
    )
    return response.choices[0].message.content