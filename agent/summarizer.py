from openai import OpenAI
from config.settings import OPENAI_API_KEY, MODEL_NAME

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_final_report(topic: str, research_data: list):

    combined_research = "\n".join(research_data)

    prompt = f"""
You are an AI research analyst.

Using the research notes below, generate a structured research report.

Topic: {topic}

Research Notes:
{combined_research}

Create sections:
1. Overview
2. Key Findings
3. Challenges
4. Future Outlook
"""

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "system", "content": "You are a professional research analyst."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content