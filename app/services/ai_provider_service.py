import time

from openai import OpenAI

from app.models.ai_provider import AIProvider
from app.repositories.ai_provider_repository import AIProviderRepository
from app.schemas.ai_provider import (
    AIProviderCreate,
    AIProviderUpdate,
)


class AIProviderService:

    def __init__(
        self,
        repository: AIProviderRepository,
    ):
        self.repository = repository

    # ---------------------------------------------------------
    # Get All Providers
    # ---------------------------------------------------------

    def get_all(self):
        return self.repository.get_all()

    # ---------------------------------------------------------
    # Get Enabled Providers
    # ---------------------------------------------------------

    def get_enabled(self):
        return self.repository.get_enabled()

    # ---------------------------------------------------------
    # Get Provider By ID
    # ---------------------------------------------------------

    def get_by_id(
        self,
        provider_id: str,
    ):
        return self.repository.get_by_id(provider_id)

    # ---------------------------------------------------------
    # Create Provider
    # ---------------------------------------------------------

    def create(
        self,
        data: AIProviderCreate,
    ):

        print("\n================ CREATE PROVIDER ================")
        print("DATA OBJECT:", data)
        print("MODEL_DUMP:", data.model_dump())
        print("NAME:", repr(data.name))
        print("PROVIDER_KEY:", repr(data.provider_key))
        print("API_KEY:", repr(data.api_key))
        print("DESCRIPTION:", repr(data.description))
        print("API_BASE:", repr(data.api_base))
        print("DEFAULT_MODEL:", repr(data.default_model))
        print("PRIORITY:", repr(data.priority))
        print("ENABLED:", repr(data.enabled))
        print("SUPPORTS_CHAT:", repr(data.supports_chat))
        print("SUPPORTS_EMBEDDINGS:", repr(data.supports_embeddings))
        print("SUPPORTS_STREAMING:", repr(data.supports_streaming))
        print("=================================================\n")

        if not data.provider_key or not data.provider_key.strip():
            raise ValueError("Provider key is required.")

        if not data.name or not data.name.strip():
            raise ValueError("Provider name is required.")

        if not data.api_key or not data.api_key.strip():
            raise ValueError("API key is required.")

        existing = self.repository.get_by_provider_key(
            data.provider_key.strip()
        )

        if existing:
            raise ValueError("Provider already exists.")

        provider = AIProvider(
            name=data.name.strip(),
            provider_key=data.provider_key.strip(),
            api_key=data.api_key.strip(),
            description=data.description,
            api_base=data.api_base,
            default_model=data.default_model,
            supports_chat=data.supports_chat,
            supports_embeddings=data.supports_embeddings,
            supports_streaming=data.supports_streaming,
            priority=data.priority,
            enabled=data.enabled,
        )

        created = self.repository.create(provider)

        print("PROVIDER CREATED:", created.id)

        return created

    # ---------------------------------------------------------
    # Update Provider
    # ---------------------------------------------------------

    def update(
        self,
        provider_id: str,
        data: AIProviderUpdate,
    ):

        provider = self.repository.get_by_id(provider_id)

        if provider is None:
            return None

        update_data = data.model_dump(
            exclude_unset=True
        )

        for key, value in update_data.items():
            setattr(provider, key, value)

        return self.repository.update(provider)

    # ---------------------------------------------------------
    # Delete Provider
    # ---------------------------------------------------------

    def delete(
        self,
        provider_id: str,
    ):

        provider = self.repository.get_by_id(provider_id)

        if provider is None:
            return False

        self.repository.delete(provider)

        return True

    # ---------------------------------------------------------
    # Enable Provider
    # ---------------------------------------------------------

    def enable(
        self,
        provider_id: str,
    ):

        provider = self.repository.get_by_id(provider_id)

        if provider is None:
            return None

        return self.repository.enable(provider)

    # ---------------------------------------------------------
    # Disable Provider
    # ---------------------------------------------------------

    def disable(
        self,
        provider_id: str,
    ):

        provider = self.repository.get_by_id(provider_id)

        if provider is None:
            return None

        return self.repository.disable(provider)

    # ---------------------------------------------------------
    # Test Provider
    # ---------------------------------------------------------

    def test(
        self,
        provider_id: str,
    ):

        provider = self.repository.get_by_id(provider_id)

        if provider is None:

            return {
                "success": False,
                "message": "Provider not found",
            }

        try:

            client = OpenAI(
                api_key=provider.api_key,
                base_url=provider.api_base or None,
            )

            start = time.time()

            client.models.list()

            latency = round(
                (time.time() - start) * 1000
            )

            return {
                "success": True,
                "provider": provider.name,
                "model": provider.default_model,
                "latency": latency,
            }

        except Exception as ex:

            return {
                "success": False,
                "message": str(ex),
            }