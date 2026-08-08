from pydantic import BaseModel


class AnalyticsOverview(BaseModel):
    requests: int
    tokens: int
    cost: float
    latency: float


class ProviderAnalytics(BaseModel):
    provider: str
    requests: int


class ModelAnalytics(BaseModel):
    model: str
    requests: int