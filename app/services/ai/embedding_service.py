from openai import OpenAI

from app.config import settings


client = OpenAI(
    api_key=settings.OPENAI_API_KEY,
)


class EmbeddingService:

    MODEL = "text-embedding-3-small"

    def create_embedding(
        self,
        text: str,
    ) -> list[float]:

        response = client.embeddings.create(
            model=self.MODEL,
            input=text,
        )

        return response.data[0].embedding


embedding_service = EmbeddingService()