import os
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, ContextTypes, MessageHandler, filters

TASKS = "المهام 📋"
WALLET = "المحفظة 💰"
WITHDRAW = "السحب 💸"
REFERRAL = "الإحالة 🔗"
PENDING = "الحسابات المعلقة ⏳"
SHOW_ID = "عرض الأيدي 🆔"
LANGUAGE = "Change Language 🌍"

# Regular (reply) keyboard. Each inner list is one row, listed left to right.
KEYBOARD = ReplyKeyboardMarkup(
    [
        [TASKS],
        [WALLET, WITHDRAW],
        [REFERRAL, PENDING],
        [SHOW_ID, LANGUAGE],
    ],
    resize_keyboard=True,
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("أهلاً بك! اختر من القائمة 👇", reply_markup=KEYBOARD)


async def show_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"الأيدي الخاص بك: {update.effective_user.id}")


def coming_soon(section: str):
    async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text(f"قسم {section} قريباً 🔜")
    return handler


def main():
    app = Application.builder().token(os.environ["BOT_TOKEN"]).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.Text([SHOW_ID]), show_id))
    # To build a section later: replace its coming_soon(...) with a real handler.
    for label in (TASKS, WALLET, WITHDRAW, REFERRAL, PENDING, LANGUAGE):
        app.add_handler(MessageHandler(filters.Text([label]), coming_soon(label)))
    app.run_polling()


if __name__ == "__main__":
    main()
