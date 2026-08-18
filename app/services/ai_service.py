from app.database.session import SessionLocal

from app.repositories.system_setting_repository import (
    SystemSettingRepository,
)

from app.repositories.ai_usage_repository import (
    AIUsageRepository,
)

from app.services.system_setting_service import (
    SystemSettingService,
)

from app.services.ai_settings_service import (
    AISettingsService,
)

from app.services.ai_usage_service import (
    AIUsageService,
)

from app.ai.manager import AIManager

from app.core.logging import get_logger


logger = get_logger(__name__)


class AIService:

    def __init__(
        self,
        ai_settings: AISettingsService,
        usage_service: AIUsageService,
    ):

        self.ai_settings = ai_settings
        self.usage_service = usage_service

        self.manager = AIManager(
            ai_settings,
        )

    # -----------------------------------------
    # Ask
    # -----------------------------------------

    def ask(
       self,
       prompt: str,
       user_id: int | None = None,
       chat_id: int | None = None,
   ):

        response = self.manager.provider().chat(
            prompt,
        )

        try:

            self.usage_service.record(
                user_id=user_id,
                chat_id=chat_id,
                provider=response.provider,
                model=response.model,
                prompt_tokens=response.usage.prompt_tokens,
                completion_tokens=response.usage.completion_tokens,
                total_tokens=response.usage.total_tokens,
                latency=response.usage.latency,
                estimated_cost=response.usage.estimated_cost,
                status="success",
    )

        except Exception as ex:

            logger.exception(
                "Failed to record AI usage: %s",
                ex,
            )

        return response

    # -----------------------------------------
    # Chat Alias
    # -----------------------------------------

    def chat(
        self,
        prompt: str,
    ):

        return self.ask(
            prompt,
        )

    # -----------------------------------------
    # Embeddings
    # -----------------------------------------

    def embeddings(
        self,
        text: str,
    ):

        return self.manager.provider().embeddings(
            text,
        )

    # -----------------------------------------
    # Test Connection
    # -----------------------------------------

    def test_connection(
        self,
    ):

        return self.manager.provider().test_connection()

    # -----------------------------------------
    # Information
    # -----------------------------------------

    def provider_name(
        self,
    ):

        return self.ai_settings.provider()

    def current_model(
        self,
    ):

        return self.ai_settings.model()


# =====================================================
# Factory
# =====================================================

def get_ai_service():

    db = SessionLocal()

    # Settings

    settings_repository = SystemSettingRepository(
        db,
    )

    settings_service = SystemSettingService(
        settings_repository,
    )

    ai_settings = AISettingsService(
        settings_service,
    )

    # Usage

    usage_repository = AIUsageRepository(
        db,
    )

    usage_service = AIUsageService(
        usage_repository,
    )

    return AIService(
        ai_settings=ai_settings,
        usage_service=usage_service,
    )


# =====================================================
# Global Instance
# =====================================================

ai_service = get_ai_service()