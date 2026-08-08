from dataclasses import dataclass


@dataclass(slots=True)
class AIUsage:

    prompt_tokens: int = 0

    completion_tokens: int = 0

    total_tokens: int = 0

    latency: float = 0.0

    estimated_cost: float = 0.0

    finish_reason: str | None = None

    def to_dict(self):

        return {
            "prompt_tokens": self.prompt_tokens,
            "completion_tokens": self.completion_tokens,
            "total_tokens": self.total_tokens,
            "latency": self.latency,
            "estimated_cost": self.estimated_cost,
            "finish_reason": self.finish_reason,
        }