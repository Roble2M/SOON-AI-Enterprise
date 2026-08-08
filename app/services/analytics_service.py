from app.repositories.analytics_repository import (
    AnalyticsRepository,
)

from app.schemas.analytics import (
    AnalyticsOverview,
    ProviderAnalytics,
    ModelAnalytics,
)


class AnalyticsService:

    def __init__(
        self,
        repository: AnalyticsRepository,
    ):
        self.repository = repository

    # -----------------------------------------
    # Dashboard Overview
    # -----------------------------------------

    def overview(self) -> AnalyticsOverview:

        data = self.repository.overview()

        return AnalyticsOverview(
            requests=data["requests"],
            tokens=data["tokens"],
            cost=data["cost"],
            latency=data["latency"],
        )

    # -----------------------------------------
    # Provider Statistics
    # -----------------------------------------

    def providers(self) -> list[ProviderAnalytics]:

        rows = self.repository.providers()

        return [
            ProviderAnalytics(
                provider=row["provider"],
                requests=row["requests"],
            )
            for row in rows
        ]

    # -----------------------------------------
    # Model Statistics
    # -----------------------------------------

    def models(self) -> list[ModelAnalytics]:

        rows = self.repository.models()

        return [
            ModelAnalytics(
                model=row["model"],
                requests=row["requests"],
            )
            for row in rows
        ]

    # -----------------------------------------
    # Today's Usage
    # -----------------------------------------

    def today(self):

        return self.repository.today()

      # -----------------------------------------
    # Daily Statistics
    # -----------------------------------------

    def daily(self):

        return self.repository.daily()

    # -----------------------------------------
    # Monthly Statistics
    # -----------------------------------------

    def monthly(self):

        return self.repository.monthly()

    # -----------------------------------------
    # Cost Statistics
    # -----------------------------------------

    def cost(self):

        return self.repository.cost()

    # -----------------------------------------
    # Token Statistics
    # -----------------------------------------

    def tokens(self):

        return self.repository.tokens()

    # -----------------------------------------
    # Latency Statistics
    # -----------------------------------------

    def latency(self):

        return self.repository.latency()