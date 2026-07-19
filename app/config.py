from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "SOON AI Enterprise"
    APP_VERSION: str = "2.0.0-alpha"

    DEBUG: bool = True

    HOST: str = "127.0.0.1"
    PORT: int = 8000

    UPLOAD_DIR: str = "uploads/documents"
    MAX_UPLOAD_SIZE: int = 50 * 1024 * 1024

    DATABASE_URL: str = "sqlite:///data/soon_ai.db"

    OPENAI_API_KEY: str = ""
    MODEL_NAME: str = "gpt-5.5"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=False,
    )


settings = Settings()