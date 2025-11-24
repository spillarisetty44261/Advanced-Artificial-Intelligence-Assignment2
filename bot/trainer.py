from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

def train_bot():
    chatbot = ChatBot(
        "TerminalBot",
        storage_adapter="chatterbot.storage.SQLStorageAdapter",
        database_uri="sqlite:///database.sqlite3"
    )

    trainer = ChatterBotCorpusTrainer(chatbot)
    trainer.train("chatterbot.corpus.english")

    print("Training complete!")

if __name__ == "__main__":
    train_bot()
