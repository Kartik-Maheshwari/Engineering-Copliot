import time

from app.config.settings import get_settings
from app.providers.factory import get_llm_provider


class ChatService:

    def __init__(self) -> None:
        start = time.perf_counter()

        self.settings = get_settings()

        print(
            f"[TIMING] Settings loaded: "
            f"{time.perf_counter() - start:.3f}s"
        )

        start = time.perf_counter()

        self.provider = get_llm_provider()

        print(
            f"[TIMING] Provider initialized: "
            f"{time.perf_counter() - start:.3f}s"
        )

    def chat(self, message: str) -> str:

        if not message.strip():
            raise ValueError("Message cannot be empty.")

        prompt = f"""
You are an AI Engineering Copilot.

Answer the user's question clearly and concisely.

User question:
{message}
"""

        start = time.perf_counter()

        print("[TIMING] Starting Gemini request...")

        answer = self.provider.generate(
            prompt=prompt,
            max_output_tokens=self.settings.max_output_tokens,
        )

        print(
            f"[TIMING] Gemini request completed: "
            f"{time.perf_counter() - start:.3f}s"
        )

        return answer