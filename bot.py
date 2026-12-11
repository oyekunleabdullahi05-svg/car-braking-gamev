import os
import logging
import threading
from flask import Flask, jsonify

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
GAME_URL = os.getenv("GAME_URL", "").strip()
GAME_SHORT_NAME = "carbraking"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)
log = logging.getLogger("car_braking_bot")

web = Flask(__name__)


@web.get("/")
def home():
    return "Car Braking Telegram Bot is running!"


@web.get("/healthz")
def health():
    return jsonify({"status": "ok"}), 200


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚗 Welcome to CAR BRAKING!\n\n"
        "Tap Play Game and brake at the right moment "
        "to avoid obstacles.\n\n"
        "Use /play whenever you want to play."
    )
    await send_game(update, context)


async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_game(update, context)


async def send_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not GAME_URL.startswith("https://"):
        await update.effective_message.reply_text(
            "The game is not configured yet."
        )
        return

    await context.bot.send_game(
        chat_id=update.effective_chat.id,
        game_short_name=GAME_SHORT_NAME
    )


async def game_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query

    if not query or not query.game_short_name:
        return

    if query.game_short_name != GAME_SHORT_NAME:
        await query.answer(text="Unknown game.", show_alert=True)
        return

    await query.answer(url=GAME_URL)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Commands:\n"
        "/start - Welcome and show game\n"
        "/play - Send the game\n"
        "/help - Show help"
    )


def run_bot():
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("play", play))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(
        CallbackQueryHandler(game_callback, game_short_name=True)
    )

    log.info("Starting Telegram bot polling...")
    application.run_polling(
        allowed_updates=Update.ALL_TYPES,
        stop_signals=None
    )


def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing.")

    if not GAME_URL.startswith("https://"):
        raise RuntimeError("GAME_URL must be a public HTTPS URL.")

    bot_thread = threading.Thread(
        target=run_bot,
        daemon=True
    )
    bot_thread.start()

    port = int(os.environ.get("PORT", 10000))

    log.info("Starting web server on port %s", port)

    web.run(
        host="0.0.0.0",
        port=port,
        use_reloader=False
    )


if __name__ == "__main__":
    main()
    
