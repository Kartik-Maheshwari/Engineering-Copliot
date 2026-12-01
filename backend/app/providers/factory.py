from app.config.settings import get_settings
from app.providers.gemini import GeminiProvider


def get_llm_provider():
    settings = get_settings()

    if settings.llm_provider == "gemini":
        return GeminiProvider(settings)

    raise ValueError(
        f"Unsupported LLM provider: {settings.llm_provider}"
    )