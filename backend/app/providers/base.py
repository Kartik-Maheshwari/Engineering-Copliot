from abc import ABC, abstractmethod


class LLMProvider(ABC):

    @abstractmethod
    def generate(
        self,
        prompt: str,
        max_output_tokens: int,
    ) -> str:
        """Generate a response from the LLM."""
        raise NotImplementedError