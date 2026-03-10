from agent.planner import create_research_plan
from agent.researcher import research_question

topic = "The impact of AI on healthcare"

plan = create_research_plan(topic)
print("Research Questions:\n", plan)

# для тесту візьмемо перше питання
first_question = plan.split("\n")[0].split(". ", 1)[1]  # виділяємо текст питання
result = research_question(first_question)
print("\nResearch result for first question:\n", result)