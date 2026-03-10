# services/memory_service.py

class AgentMemory:
    """Проста пам’ять агента для збереження питань та результатів"""

    def __init__(self):
        self.memory = {}

    def add(self, question: str, answer: str):
        """Додає пару question → answer"""
        self.memory[question] = answer

    def get(self, question: str):
        """Повертає відповідь, якщо питання вже було в пам’яті"""
        return self.memory.get(question)

    def all(self):
        """Повертає всю пам’ять"""
        return self.memory