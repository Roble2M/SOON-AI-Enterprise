import time

from openai import OpenAI

from app.ai.base import AIProvider
from app.ai.response import AIResponse
from app.ai.usage import AIUsage
from app.ai.pricing import estimate_cost


class OpenAIProvider(AIProvider):

    def __init__(
        self,
        api_key: str,
        model: str,
    ):

        self.client = OpenAI(
            api_key=api_key,
        )

        self.model = model

    # -------------------------------------------------
    # Chat
    # -------------------------------------------------

    def chat(
        self,
        prompt: str,
    ) -> AIResponse:

        start = time.perf_counter()

        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )

        latency = time.perf_counter() - start

        usage_data = getattr(
            response,
            "usage",
            None,
        )

        prompt_tokens = 0
        completion_tokens = 0
        total_tokens = 0

        if usage_data:

            prompt_tokens = getattr(
                usage_data,
                "input_tokens",
                0,
            )

            completion_tokens = getattr(
                usage_data,
                "output_tokens",
                0,
            )

            total_tokens = getattr(
                usage_data,
                "total_tokens",
                prompt_tokens + completion_tokens,
            )

        usage = AIUsage(
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            latency=latency,
            estimated_cost=estimate_cost(
            provider="openai",
            model=self.model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
        ),
            finish_reason="completed",
        )

        return AIResponse(
            answer=response.output_text,
            provider="openai",
            model=self.model,
            usage=usage,
        )

    # -------------------------------------------------
    # Embeddings
    # -------------------------------------------------

    def embeddings(
        self,
        text: str,
    ):

        response = self.client.embeddings.create(
            model="text-embedding-3-small",
            input=text,
        )

        return response.data[0].embedding

    # -------------------------------------------------
    # Test Connection
    # -------------------------------------------------

    def test_connection(self):

        try:

            result = self.chat(
                "Reply ONLY with OK",
            )

            return {
                "success": True,
                "message": result.answer,
                "provider": result.provider,
                "model": result.model,
            }

        except Exception as ex:

            return {
                "success": False,
                "message": str(ex),
            }