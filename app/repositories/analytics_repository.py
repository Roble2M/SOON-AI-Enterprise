from app.repositories.ai_usage_repository import (
    AIUsageRepository,
)


class AnalyticsRepository:

    def __init__(
        self,
        ai_usage_repository: AIUsageRepository,
    ):
        self.ai_usage = ai_usage_repository

    # -----------------------------------------
    # Dashboard Overview
    # -----------------------------------------

    def overview(self):

        return self.ai_usage.statistics()

    # -----------------------------------------
    # Provider Statistics
    # -----------------------------------------

    def providers(self):

        return self.ai_usage.provider_statistics()

    # -----------------------------------------
    # Model Statistics
    # -----------------------------------------

    def models(self):

        return self.ai_usage.model_statistics()

    # -----------------------------------------
    # Today's Usage
    # -----------------------------------------

    def today(self):

        return self.ai_usage.today()

    # -----------------------------------------
    # Daily Statistics
    # -----------------------------------------

    def daily(self):

        return self.ai_usage.daily_statistics()

    # -----------------------------------------
    # Monthly Statistics
    # -----------------------------------------

    def monthly(self):

        return self.ai_usage.monthly_statistics()

    # -----------------------------------------
    # Cost Trend
    # -----------------------------------------

    def cost(self):

        return self.ai_usage.cost_statistics()

    # -----------------------------------------
    # Token Trend
    # -----------------------------------------

    def tokens(self):

        return self.ai_usage.token_statistics()

    # -----------------------------------------
    # Latency Trend
    # -----------------------------------------

    def latency(self):

        return self.ai_usage.latency_statistics()