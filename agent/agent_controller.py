from agent.planner import create_research_plan
from agent.researcher import research_question
from agent.summarizer import generate_final_report
from services.memory_service import AgentMemory


class ResearchAgent:

    def __init__(self):
        # ініціалізуємо пам'ять агента
        self.memory = AgentMemory()

    def run(self, topic: str):

        print("Step 1: Creating research plan...\n")

        plan = create_research_plan(topic)

        questions = []
        for line in plan.split("\n"):
            if ". " in line:
                questions.append(line.split(". ", 1)[1])

        print("Research questions:")
        print(questions)

        research_results = []

        print("\nStep 2: Researching each question...\n")

        for question in questions:
            print(f"Researching: {question}")

            # перевіряємо чи відповідь вже є у пам'яті
            cached = self.memory.get(question)

            if cached:
                print("Found in memory")
                result = cached
            else:
                result = research_question(question)
                self.memory.add(question, result)

            research_results.append(result)

        print("\nStep 3: Generating final report...\n")

        report = generate_final_report(topic, research_results)

        return report