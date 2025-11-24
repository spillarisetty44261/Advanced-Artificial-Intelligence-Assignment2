from chatterbot import ChatBot

def start_terminal_chat():
    bot = ChatBot(
        "TerminalBot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri="sqlite:///database.sqlite3"
    )

    print("Chatbot ready! Type 'quit' to exit.\n")

    while True:
        user_input = input("user: ")

        if user_input.lower() in ["quit", "exit"]:
            print("bot: Goodbye!")
            break

        response = bot.get_response(user_input)
        print(f"bot: {response}")

if __name__ == "__main__":
    start_terminal_chat()
