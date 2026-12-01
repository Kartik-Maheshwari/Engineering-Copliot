from app.config.settings import get_settings
from app.providers.factory import get_llm_provider


class ChatService:

    def __init__(self) -> None:
        self.settings = get_settings()
        self.provider = get_llm_provider()

    def chat(self, message: str) -> str:

        if not message.strip():
            raise ValueError("Message cannot be empty.")

        prompt = f"""
You are an AI Engineering Copilot.

Answer the user's question clearly and concisely.

User question:
{message}
"""

        return self.provider.generate(
            prompt=prompt,
            max_output_tokens=self.settings.max_output_tokens,
        )