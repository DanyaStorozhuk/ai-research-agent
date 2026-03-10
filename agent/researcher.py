from config.settings import OPENAI_API_KEY
from openai import OpenAI
from tools.wikipedia_tool import search_wikipedia

client = OpenAI(api_key=OPENAI_API_KEY)


def summarize_text(text: str) -> str:
    """Summarize text using LLM"""

    prompt = f"Summarize the following text in 3 sentences:\n{text}"

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert summarizer."},
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content


def research_question(question: str) -> str:
    """Research a question using Wikipedia and summarize"""

    wiki_text = search_wikipedia(question)

    summary = summarize_text(wiki_text)

    return summary