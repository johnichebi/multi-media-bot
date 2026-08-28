import os
from telegram import Update
from telegram.error import TimedOut
from telegram.ext import (
    Application, CommandHandler, MessageHandler,
    ContextTypes, filters, ConversationHandler
)
from telegram.request import HTTPXRequest
import dotenv
import downloader_engine

dotenv.load_dotenv()

TELEGRAM_TOKEN = os.getenv('TELEGRAM_TOKEN')

print("Running...")

async def start(update: Update, context:ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Download media across multiple social platforms! \n\n"
        "Supported platforms are: \n"
        "📸 Instagram \n"
        "▶️ YouTube \n"
        "🎵 TikTok \n"
        "🐦 Twitter/X \n"
    )

async def handle_message(update: Update, context:ContextTypes.DEFAULT_TYPE):
    message_ = await update.message.reply_text("Downloading...⏳")
    chat_id = update.effective_chat.id
    user = update.effective_user
    user_id = user.id
    user_text = update.message.text
    URL = user_text.strip()
    filepath = downloader_engine.url_router(URL)
    if not filepath:
        await message_.edit_text("Download failed. Check the link and try again.")
        return  
    if isinstance(filepath, str):
        filepath = [filepath]
    try:
        print(filepath)
        for path in filepath:
            ext = path.split('.')[-1].lower()
            if ext in ('mp4', 'mov', 'webm'):
                with open(path, 'rb') as f:
                    await context.bot.send_video(chat_id, video=f)
            elif ext in ('img', 'jpg', 'jpeg', 'png', 'webp'):
                with open(path, 'rb') as f:
                    await context.bot.send_photo(chat_id, photo=f)
            else:
                with open(path, 'rb') as f:
                    await context.bot.send_document(chat_id, document=f)
        await message_.edit_text("Downloaded successfully ✅")
    except TimedOut:
        await update.message.reply_text("Upload timeout. Try again or check your internet connection.")
    finally:
        for path in filepath:
            os.remove(path)

if __name__ == '__main__':
    request_config = HTTPXRequest(write_timeout=120, read_timeout=120, connect_timeout=60)
    app = Application.builder().token(TELEGRAM_TOKEN).request(request_config).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    app.run_polling()