from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
)
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
)

# ==========================
# Replace with your Bot Token
# ==========================
BOT_TOKEN = "8837897777:AAGgAW6s2nwYijwr3bW3nZuzkrgbX0geg_Q"


WELCOME_TEXT = """
🌟 *স্বাগতম!*

🤝 আমাদের Help Line Bot-এ আপনাকে স্বাগতম।

নিচের একটি অপশন নির্বাচন করুন।
"""

WAIT_TEXT = """
⏳ *একটু অপেক্ষা করুন...*

👨‍💼 আমাদের একজন এডমিন খুব শীঘ্রই আপনার সাথে যোগাযোগ করবেন।

❤️ ধন্যবাদ।
"""


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    keyboard = [
        [
            InlineKeyboardButton(
                "💰 ডিপোজিট সমস্যা",
                callback_data="deposit"
            )
        ],
        [
            InlineKeyboardButton(
                "💸 উত্তোলন সমস্যা",
                callback_data="withdraw"
            )
        ],
        [
            InlineKeyboardButton(
                "👨‍💼 গ্রাহক সেবা",
                callback_data="support"
            )
        ]
    ]

    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        WELCOME_TEXT,
        parse_mode="Markdown",
        reply_markup=reply_markup
    )


async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):

    query = update.callback_query

    await query.answer()

    await query.edit_message_text(
        WAIT_TEXT,
        parse_mode="Markdown"
    )


def main():

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))

    print("✅ Help Line Bot Started...")

    app.run_polling()


if __name__ == "__main__":
    main()
0

