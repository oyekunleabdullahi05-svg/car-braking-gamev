import os
import logging
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
GAME_URL = os.getenv("GAME_URL", "").strip()  # Must be a public HTTPS URL to game/index.html
GAME_SHORT_NAME = "carbraking"

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("car_braking_bot")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🚗 Welcome to CAR BRAKING!\n\n"
        "Tap Play Game and brake at the right moment to avoid obstacles.\n"
        "Use /play whenever you want to play."
    )
    await send_game(update, context)

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_game(update, context)

async def send_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not GAME_URL.startswith("https://"):
        await update.effective_message.reply_text(
            "The game is not published yet. The owner must set GAME_URL to its public HTTPS address."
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
    if not GAME_URL.startswith("https://"):
        await query.answer(text="Game is not published yet. Please try again later.", show_alert=True)
        return
    await query.answer(url=GAME_URL)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Commands:\n/start - Welcome and show game\n/play - Send the game\n/help - Show help")

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN is missing. Set it as an environment variable.")
    if not GAME_URL.startswith("https://"):
        log.warning("GAME_URL is not set to a public HTTPS URL. Publish the game before testing in Telegram.")
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("play", play))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CallbackQueryHandler(game_callback, game_short_name=True))
    log.info("Car Braking bot is running.")
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
