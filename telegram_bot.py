import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes
from gemini_core import ask

# ⚠️ Mets ton token Telegram Bot ici (obtenu via @BotFather)
TELEGRAM_TOKEN = "8743836544:AAH687YVsg5S3yUQDy1Q5xNvlhIg5S5LKJE"

logging.basicConfig(level=logging.INFO)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Salam! Je suis ton bot Gemini. Pose-moi n'importe quelle question!")


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    await update.message.reply_text("⏳ Je réfléchis...")
    response = ask(user_text)
    await update.message.reply_text(response)


if __name__ == "__main__":
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("✅ Bot Telegram lancé...")
    app.run_polling()
