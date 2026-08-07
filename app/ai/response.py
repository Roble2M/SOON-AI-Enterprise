from dataclasses import dataclass
from typing import Optional
from datetime import datetime


@dataclass(slots=True)
class AIResponse:
    answer: str

    provider: str
    model: str

    prompt_tokens: int = 0
    completion_tokens: int = 0
    total_tokens: int = 0

    latency: float = 0.0
    estimated_cost: float = 0.0

    finish_reason: Optional[str] = None

    created_at: datetime = datetime.utcnow()

    metadata: Optional[dict] = None

    @property
    def success(self) -> bool:
        return bool(self.answer)

    def to_dict(self):

        return {
            "answer": self.answer,
            "provider": self.provider,
            "model": self.model,
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "total_tokens": self.total_tokens,
            "latency": self.latency,
            "estimated_cost": self.estimated_cost,
            "finish_reason": self.finish_reason,
            "created_at": self.created_at.isoformat(),
            "metadata": self.metadata or {},
        }