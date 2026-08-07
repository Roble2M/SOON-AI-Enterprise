from app.ai.openai_provider import OpenAIProvider

# Future Providers
# from app.ai.ollama_provider import OllamaProvider
# from app.ai.gemini_provider import GeminiProvider
# from app.ai.claude_provider import ClaudeProvider
# from app.ai.azure_provider import AzureProvider


class AIProviderFactory:

    _providers = {
        "openai": OpenAIProvider,

        # Future
        # "ollama": OllamaProvider,
        # "gemini": GeminiProvider,
        # "claude": ClaudeProvider,
        # "azure": AzureProvider,
    }

    @classmethod
    def register(
        cls,
        name: str,
        provider_class,
    ):
        cls._providers[name.lower()] = provider_class

    @classmethod
    def supported_providers(cls):
        return list(cls._providers.keys())

    @classmethod
    def create(
        cls,
        provider: str,
        api_key: str,
        model: str,
    ):

        provider = provider.lower()

        if provider not in cls._providers:
            raise ValueError(
                f"Unsupported AI Provider: {provider}"
            )

        provider_class = cls._providers[provider]

        return provider_class(
            api_key=api_key,
            model=model,
        )