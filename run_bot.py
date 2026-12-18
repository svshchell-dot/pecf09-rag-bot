import os
from dotenv import load_dotenv
from main import initialize_system
from telegram_bot import TelegramRAGBot

load_dotenv()
token = os.getenv("TELEGRAM_BOT_TOKEN")
if not token:
    raise SystemExit("TELEGRAM_BOT_TOKEN not set in .env")

embedding_store, rag_assistant, cache, logger = initialize_system()
bot = TelegramRAGBot(
    token=token,
    rag_assistant=rag_assistant,
    cache=cache,
    logger=logger
)
bot.run()
