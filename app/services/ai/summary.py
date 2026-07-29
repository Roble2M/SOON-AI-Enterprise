from app.services.ai.client import client
from app.services.ai.prompts import executive_summary_prompt


class SummaryService:

    def summarize(self, document_text: str) -> dict:

        try:
            prompt = executive_summary_prompt()

            response = client.responses.create(
                model="gpt-5.5",
                input=[
                    {
                        "role": "system",
                        "content": prompt,
                    },
                    {
                        "role": "user",
                        "content": document_text,
                    },
                ],
            )

            return {
                "success": True,
                "summary": response.output_text,
                "model": "gpt-5.5",
            }

        except Exception as e:
            return {
                "success": False,
                "error": str(e),
            }


summary_service = SummaryService()