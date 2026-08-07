from app.database.session import SessionLocal

from app.repositories.system_setting_repository import (
    SystemSettingRepository,
)

from app.services.system_setting_service import (
    SystemSettingService,
)

from app.services.ai_settings_service import (
    AISettingsService,
)

from app.ai.manager import AIManager

from app.core.logging import get_logger


logger = get_logger(__name__)


class AIService:

    def __init__(
        self,
        ai_settings: AISettingsService,
    ):
        self.ai_settings = ai_settings

        self.manager = AIManager(
            ai_settings,
        )

    # -----------------------------------------
    # Ask
    # -----------------------------------------

    def ask(
        self,
        prompt: str,
    ):

        return self.manager.chat(
            prompt,
        )

    # -----------------------------------------
    # Alias
    # -----------------------------------------

    def chat(
        self,
        prompt: str,
    ):

        return self.ask(prompt)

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

    def test_connection(self):

        return self.manager.provider().test_connection()

    # -----------------------------------------
    # Information
    # -----------------------------------------

    def provider_name(self):

        return self.ai_settings.provider()

    def current_model(self):

        return self.ai_settings.model()


# =====================================================
# Factory
# =====================================================

def get_ai_service():

    db = SessionLocal()

    repository = SystemSettingRepository(
        db,
    )

    settings_service = SystemSettingService(
        repository,
    )

    ai_settings = AISettingsService(
        settings_service,
    )

    return AIService(
        ai_settings,
    )


# =====================================================
# Global Instance
# =====================================================

ai_service = get_ai_service()