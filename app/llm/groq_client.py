from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()


class GroqClient:
    """
    Enterprise Groq Client for Legal RAG.
    """

    def __init__(self):

        self.client = Groq(
            api_key=os.getenv("GROQ_API_KEY")
        )

        self.model_name = os.getenv(
            "MODEL_NAME",
            "llama3-70b-8192"
        )

    def generate_response(
        self,
        prompt: str
    ) -> str:

        completion = self.client.chat.completions.create(
            model=self.model_name,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an Enterprise AI Governance "
                        "and EU AI Act Compliance Assistant. "
                        "Answer ONLY from the provided context. "
                        "Do not hallucinate or invent laws."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.2
        )

        return completion.choices[0].message.content