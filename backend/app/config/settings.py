from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "AI Engineering Copilot"

    llm_provider: str = "gemini"
    gemini_api_key: str

    gemini_model: str = "gemini-3.5-flash-lite"

    max_input_tokens: int = 2000
    max_output_tokens: int = 800

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings()