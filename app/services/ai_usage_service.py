from app.repositories.ai_usage_repository import (
    AIUsageRepository,
)


class AIUsageService:

    def __init__(
        self,
        repository: AIUsageRepository,
    ):
        self.repository = repository

    # -----------------------------------------
    # Record Usage
    # -----------------------------------------

    def record(
        self,
        user_id: int | None,
        chat_id: int | None,
        provider: str,
        model: str,
        prompt_tokens: int,
        completion_tokens: int,
        total_tokens: int,
        latency: float,
        estimated_cost: float,
        status: str = "success",
    ):

        return self.repository.create(
            user_id=user_id,
            chat_id=chat_id,
            provider=provider,
            model=model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            latency=latency,
            estimated_cost=estimated_cost,
            status=status,
        )

    # -----------------------------------------
    # Dashboard Summary
    # -----------------------------------------

    def dashboard(self):

        return self.repository.statistics()

    # -----------------------------------------
    # Provider Statistics
    # -----------------------------------------

    def provider_summary(self):

        return self.repository.provider_statistics()

    # -----------------------------------------
    # Model Statistics
    # -----------------------------------------

    def model_summary(self):

        return self.repository.model_statistics()

    # -----------------------------------------
    # Today's Usage
    # -----------------------------------------

    def today(self):

        return self.repository.today()

    # -----------------------------------------
    # All Records
    # -----------------------------------------

    def list_all(self):

        return self.repository.get_all()