import time

from openai import OpenAI

from app.ai.base import AIProvider
from app.ai.response import AIResponse
from app.ai.exceptions import AIProviderError
from app.core.logging import get_logger

logger = get_logger(__name__)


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

        try:

            response = self.client.responses.create(
                model=self.model,
                input=prompt,
            )

            latency = round(
                time.perf_counter() - start,
                3,
            )

            usage = getattr(
                response,
                "usage",
                None,
            )

            prompt_tokens = 0
            completion_tokens = 0
            total_tokens = 0

            if usage:

                prompt_tokens = getattr(
                    usage,
                    "input_tokens",
                    0,
                )

                completion_tokens = getattr(
                    usage,
                    "output_tokens",
                    0,
                )

                total_tokens = getattr(
                    usage,
                    "total_tokens",
                    prompt_tokens + completion_tokens,
                )

            logger.info(
                "OpenAI | Model=%s | Tokens=%s | Latency=%.3fs",
                self.model,
                total_tokens,
                latency,
            )

            return AIResponse(
                answer=response.output_text,
                provider="OpenAI",
                model=self.model,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                latency=latency,
                estimated_cost=0.0,
                finish_reason="stop",
                metadata={},
            )

        except Exception as ex:

            logger.exception(
                "OpenAI Provider Error"
            )

            raise AIProviderError(
                str(ex)
            ) from ex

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
                "Reply ONLY with OK"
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