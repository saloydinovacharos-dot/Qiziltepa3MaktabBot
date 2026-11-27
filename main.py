import os
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler,
    MessageHandler, ContextTypes, filters
)

TOKEN = os.getenv("BOT_TOKEN")

MENU = [
    ["📅 Dars jadvali", "🎯 To‘garaklar"],
    ["📝 Murojaatlar", "📢 Yangiliklar"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = ReplyKeyboardMarkup(
        MENU, resize_keyboard=True
    )
    await update.message.reply_text(
        "Assalomu alaykum!\n"
        "Qiziltepa 3-maktab rasmiy botiga xush kelibsiz!",
        reply_markup=keyboard
    )

async def messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "📅 Dars jadvali":
        answer = "📅 Dars jadvali:\nHozircha jadval joylanmagan."
    elif text == "🎯 To‘garaklar":
        answer = "🎯 Maktab to‘garaklari haqida ma’lumot tez orada joylanadi."
    elif text == "📝 Murojaatlar":
        answer = "📝 Murojaatingizni shu yerga yozib yuboring."
        context.user_data["contact"] = True
    elif text == "📢 Yangiliklar":
        answer = "📢 Maktab yangiliklari tez orada joylanadi."
    elif context.user_data.get("contact"):
        answer = "✅ Murojaatingiz qabul qilindi. Rahmat!"
        context.user_data["contact"] = False
    else:
        answer = "Iltimos, menyudagi tugmalardan foydalaning."

    await update.message.reply_text(answer)

def main():
    if not TOKEN:
        raise ValueError("BOT_TOKEN sozlanmagan!")

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, messages))
    print("Bot ishga tushdi!")
    app.run_polling()

if __name__ == "__main__":
    main()
