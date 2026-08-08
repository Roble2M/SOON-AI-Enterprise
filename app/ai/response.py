from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional

from app.ai.usage import AIUsage


@dataclass(slots=True)
class AIResponse:

    answer: str

    provider: str

    model: str

    usage: AIUsage = field(default_factory=AIUsage)

    created_at: datetime = field(default_factory=datetime.utcnow)

    metadata: Optional[dict] = None

    @property
    def success(self):

        return bool(self.answer)

    def to_dict(self):

        return {
            "answer": self.answer,
            "provider": self.provider,
            "model": self.model,
            "usage": self.usage.to_dict(),
            "created_at": self.created_at.isoformat(),
            "metadata": self.metadata or {},
        }