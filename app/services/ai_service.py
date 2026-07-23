from openai import OpenAI

from app.config import settings

client = OpenAI(api_key=settings.OPENAI_API_KEY)


class AIService:

    def ask(self, prompt: str) -> str:

        try:

            response = client.responses.create(
                model=settings.MODEL_NAME,
                input=[
                    {
                        "role": "system",
                        "content": (
                            "You are SOON AI Enterprise Assistant. "
                            "You help users analyze documents, answer questions, "
                            "summarize files, and assist with enterprise workflows."
                        ),
                    },
                    {
                        "role": "user",
                        "content": prompt,
                    },
                ],
            )

            return response.output_text

        except Exception as e:
            return f"AI Error: {str(e)}"


ai_service = AIService()