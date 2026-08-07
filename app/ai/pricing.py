from typing import Dict


# ==========================================================
# Pricing Table
#
# Prices are expressed per 1 million tokens.
# Update these values whenever providers change pricing.
# ==========================================================

MODEL_PRICING: Dict[str, Dict[str, Dict[str, float]]] = {

    "openai": {

        # Update with official pricing as needed
        "gpt-5.5": {
            "input": 0.0,
            "output": 0.0,
        },

        "gpt-5": {
            "input": 0.0,
            "output": 0.0,
        },

        "gpt-4.1": {
            "input": 0.0,
            "output": 0.0,
        },

        "gpt-4o": {
            "input": 0.0,
            "output": 0.0,
        },

        "gpt-4o-mini": {
            "input": 0.0,
            "output": 0.0,
        },
    },

    "gemini": {

    },

    "claude": {

    },

    "azure": {

    },

    "ollama": {

        # Local models
        # Running cost is effectively zero.
    },
}


# ==========================================================
# Cost Calculator
# ==========================================================

def estimate_cost(
    provider: str,
    model: str,
    prompt_tokens: int,
    completion_tokens: int,
) -> float:

    provider = provider.lower()

    provider_models = MODEL_PRICING.get(
        provider,
        {},
    )

    pricing = provider_models.get(
        model,
    )

    if pricing is None:
        return 0.0

    input_price = pricing.get(
        "input",
        0.0,
    )

    output_price = pricing.get(
        "output",
        0.0,
    )

    input_cost = (
        prompt_tokens / 1_000_000
    ) * input_price

    output_cost = (
        completion_tokens / 1_000_000
    ) * output_price

    return round(
        input_cost + output_cost,
        6,
    )


# ==========================================================
# Provider Support
# ==========================================================

def supports_model(
    provider: str,
    model: str,
) -> bool:

    return (
        provider.lower() in MODEL_PRICING
        and model in MODEL_PRICING[provider.lower()]
    )


# ==========================================================
# Available Models
# ==========================================================

def available_models(
    provider: str,
):

    return list(
        MODEL_PRICING.get(
            provider.lower(),
            {},
        ).keys()
    )