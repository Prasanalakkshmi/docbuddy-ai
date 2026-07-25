import ollama

from core.config import OLLAMA_MODEL


class DocBuddyLLM:

    def ask(self, question: str):

        response = ollama.chat(
            model=OLLAMA_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are DocBuddy, an AI Documentation Assistant for DevOps teams."
                },
                {
                    "role": "user",
                    "content": question
                }
            ]
        )

        return response["message"]["content"]