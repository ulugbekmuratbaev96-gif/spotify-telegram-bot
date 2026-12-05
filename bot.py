
import os
from urllib.parse import quote

from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["Search music"],
        ["Popular music"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "Welcome to Spotify Bot!\n"
        "Send me a song or artist name.",
        reply_markup=reply_markup
    )


async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.message.text

    if query == "Popular music":
        query = "popular hits"

    url = "https://open.spotify.com/search/" + quote(query)

    await update.message.reply_text(
        f"Music search: {query}\n{url}"
    )


def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND,
        search
    ))

    print("Spotify Bot is running!")
    app.run_polling()


if __name__ == "__main__":
    main()
  
