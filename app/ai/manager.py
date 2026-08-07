from app.ai.factory import AIProviderFactory
from app.ai.exceptions import AIError
from app.services.ai_settings_service import AISettingsService
from app.core.logging import get_logger

logger = get_logger(__name__)


class AIManager:

    def __init__(
        self,
        settings: AISettingsService,
    ):
        self.settings = settings

    # -----------------------------------------
    # Provider
    # -----------------------------------------

    def provider(self):

        return AIProviderFactory.create(
            provider=self.settings.provider(),
            api_key=self.settings.api_key(),
            model=self.settings.model(),
        )

    # -----------------------------------------
    # Chat
    # -----------------------------------------

    def chat(
        self,
        prompt: str,
    ):

        try:

            logger.info(
                "Using AI Provider=%s Model=%s",
                self.settings.provider(),
                self.settings.model(),
            )

            return self.provider().chat(prompt)

        except AIError:

            raise

        except Exception as ex:

            logger.exception(ex)

            raise