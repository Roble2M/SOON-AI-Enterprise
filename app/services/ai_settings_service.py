from app.services.system_setting_service import (
    SystemSettingService,
)


class AISettingsService:

    def __init__(
        self,
        settings_service: SystemSettingService,
    ):
        self.settings_service = settings_service

    # -----------------------------------------
    # Get Setting
    # -----------------------------------------

    def get(self, key: str, default=None):

        setting = self.settings_service.get_setting(key)

        if setting is None:
            return default

        return setting.value

    # -----------------------------------------
    # Provider
    # -----------------------------------------

    def provider(self):
        return self.get(
            "ai_provider",
            "openai",
        )

    # -----------------------------------------
    # API Key
    # -----------------------------------------

    def api_key(self):
        key = self.get(
            "openai_api_key",
            "",
        )

        print("=" * 60)
        print("API KEY FROM DATABASE:", repr(key))
        print("=" * 60)

        return key

    # -----------------------------------------
    # Model
    # -----------------------------------------

    def model(self):
        return self.get(
            "openai_model",
            "gpt-5.5",
        )

    # -----------------------------------------
    # Temperature
    # -----------------------------------------

    def temperature(self):

        value = self.get(
            "temperature",
            "0.2",
        )

        return float(value)

    # -----------------------------------------
    # Max Tokens
    # -----------------------------------------

    def max_tokens(self):

        value = self.get(
            "max_tokens",
            "4096",
        )

        return int(value)