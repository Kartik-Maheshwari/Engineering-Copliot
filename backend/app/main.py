from app.api.chat import ChatRequest, handle_chat


def main() -> None:
    message = input("You: ")

    request = ChatRequest(message=message)

    response = handle_chat(request)

    print("\nCopilot:")
    print(response.answer)


if __name__ == "__main__":
    main()