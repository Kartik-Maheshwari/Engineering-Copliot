from pydantic import BaseModel, Field

from app.services.chat_service import ChatService


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=8000)


class ChatResponse(BaseModel):
    answer: str


def handle_chat(request: ChatRequest) -> ChatResponse:
    service = ChatService()

    answer = service.chat(request.message)

    return ChatResponse(answer=answer)