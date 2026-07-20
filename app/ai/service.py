from app.ai.client import client
from app.ai.prompts import (
    SYSTEM_QA,
    SYSTEM_SUMMARIZER,
)


class AIService:

    def __init__(self):
        if client is None:
            raise RuntimeError(
                "OPENAI_API_KEY is not configured."
            )

    def chat(
        self,
        system_prompt: str,
        user_prompt: str,
        model: str = "gpt-5.5",
    ) -> str:

        response = client.responses.create(
            model=model,
            input=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
        )

        return response.output_text

    def summarize_document(
        self,
        document_text: str,
    ) -> str:

        return self.chat(
            system_prompt=SYSTEM_SUMMARIZER,
            user_prompt=document_text,
        )

    def ask_document(
        self,
        document_text: str,
        question: str,
    ) -> str:

        prompt = f"""
Document:

{document_text}

Question:

{question}
"""

        return self.chat(
            system_prompt=SYSTEM_QA,
            user_prompt=prompt,
        )