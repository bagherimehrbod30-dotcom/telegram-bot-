import logging
from urllib.parse import quote_plus

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

TOKEN = "8829812067:AAGBWt0QTDHxY5Plo6vr6fzYfDT_u07T5eY"

logging.basicConfig(level=logging.INFO)

POPULAR = {
    "reza sadeghi": "Reza Sadeghi",
    "shadmehr": "Shadmehr Aghili",
    "yas": "Yas",
    "mohsen yeganeh": "Mohsen Yeganeh",
    "hichkas": "Hichkas",
    "sasy": "Sasy",
    "hamid hiraad": "Hamid Hiraad",
    "amir tataloo": "Amir Tataloo",
    "ali yasini": "Ali Yasini",
    "erfan tahmasbi": "Erfan Tahmasbi",
    "mehrad hidden": "Mehrad Hidden",
    "ho3ein": "Ho3ein",
    "taham": "Taham",
    "amin rostami": "Amin Rostami",
    "mohammad reza shajarian": "Mohammad Reza Shajarian",
    "homayoun shajarian": "Homayoun Shajarian",
    "shahram shabpareh": "Shahram Shabpareh",
    "moein": "Moein",
    "hayedeh": "Hayedeh",
    "googoosh": "Googoosh",
    "ebi": "Ebi",
    "dariush": "Dariush",
    "farhad": "Farhad",
    "viguen": "Viguen",
    "mohammad noori": "Mohammad Noori",
    "kiosk": "Kiosk",
    "chaartaar": "Chaartaar",
    "o-hum": "O-Hum",
    "pallett": "Pallett",
    "radio tehran": "Radio Tehran",
    "shahin najafi": "Shahin Najafi",
    "saeed shayesteh": "Saeed Shayesteh",
}

def normalize_query(text: str) -> str:
    if not text:
        return ""
    query = text.strip().lower()
    for key, value in POPULAR.items():
        if key in query:
            return value
    return text.strip()

def build_keyboard(query: str) -> InlineKeyboardMarkup:
    encoded = quote_plus(query)
    keyboard = [
        [
            InlineKeyboardButton("Spotify", url=f"https://open.spotify.com/search/{encoded}"),
            InlineKeyboardButton("YouTube", url=f"https://www.youtube.com/results?search_query={encoded}"),
        ],
        [
            InlineKeyboardButton("YouTube Music", url=f"https://music.youtube.com/search?q={encoded}"),
            InlineKeyboardButton("SoundCloud", url=f"https://soundcloud.com/search?q={encoded}"),
        ],
    ]
    return InlineKeyboardMarkup(keyboard)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Hello!\n\nSend a song or artist name.\n\nCommands:\n/popular\n/help"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text("Just send a song or artist name.")

async def popular(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    text = "Popular list:\n\n"
    for name in POPULAR:
        text += f"• {name}\n"
    await update.message.reply_text(text)

async def search_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.message.text:
        return

    query = normalize_query(update.message.text)
    keyboard = build_keyboard(query)

    await update.message.reply_text(
        f"Result for: {query}\n\nTap the buttons:",
        reply_markup=keyboard,
        disable_web_page_preview=True,
    )

def main() -> None:
    if TOKEN == "YOUR_BOT_TOKEN_HERE":
        print("Error: Put your real bot token in TOKEN")
        return

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("popular", popular))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, search_handler))

    print("Bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()