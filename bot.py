from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8576656755:AAEhkqButJRPGysoCcQqT6Ip0ICG3xBTjuk"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["📥 Xizmatlar", "ℹ️ Yordam"],
        ["📞 Aloqa"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        keyboard,
        resize_keyboard=True
    )

    await update.message.reply_text(
        "👋 MediaFlow ga xush kelibsiz!",
        reply_markup=reply_markup
    )

async def buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "📥 Xizmatlar":
        keyboard = [
            ["⭐ Telegram Premium"],
            ["🎮 PUBG Mobile UC"],
            ["🔙 Orqaga"]
        ]

        reply_markup = ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )

        await update.message.reply_text(
            "📥 Xizmatni tanlang:",
            reply_markup=reply_markup
        )

    elif text == "⭐ Telegram Premium":
        keyboard = [
            ["📞 Buyurtma berish"],
            ["🔙 Orqaga"]
        ]

        reply_markup = ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )

        await update.message.reply_text(
            "⭐ Telegram Premium narxlari:\n\n"
            "1 oylik Premium ⭐️ 50.000 UZS 💵\n"
            "3 oylik Premium ⭐️ 170.000 UZS 💵\n"
            "6 oylik Premium ⭐️ 230.000 UZS 💵\n"
            "12 oylik Premium ⭐️ 390.000 UZS 💵\n\n"
            "Buyurtma berish uchun quyidagi tugmani bosing.",
            reply_markup=reply_markup
        )

    elif text == "🎮 PUBG Mobile UC":
        keyboard = [
            ["📞 Buyurtma berish"],
            ["🔙 Orqaga"]
        ]

        reply_markup = ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )

        await update.message.reply_text(
            "🎮 PUBG Mobile UC narxlari:\n\n"
            "💵 60 UC - 13.000 UZS\n"
            "💵 120 UC - 26.000 UZS\n"
            "💵 180 UC - 39.000 UZS\n"
            "💵 325 UC - 60.000 UZS\n"
            "💵 385 UC - 73.000 UZS\n"
            "💵 660 UC - 117.000 UZS\n"
            "💵 720 UC - 130.000 UZS\n"
            "💵 985 UC - 177.000 UZS\n"
            "💵 1320 UC - 234.000 UZS\n"
            "💵 1800 UC - 300.000 UZS\n"
            "💵 2120 UC - 360.000 UZS\n"
            "💵 2460 UC - 417.000 UZS\n"
            "💵 3850 UC - 570.000 UZS\n"
            "💵 5650 UC - 870.000 UZS\n"
            "💵 8100 UC - 1.150.000 UZS\n"
            "💵 16200 UC - 2.300.000 UZS\n"
            "💵 24300 UC - 3.450.000 UZS\n"
            "💵 32400 UC - 4.600.000 UZS\n\n"
            "Buyurtma berish uchun quyidagi tugmani bosing.",
            reply_markup=reply_markup
        )

    elif text == "📞 Buyurtma berish":
        await update.message.reply_text(
            "📞 Buyurtma uchun admin:\n@allaberganovxorazmiy"
        )

    elif text == "🔙 Orqaga":
        keyboard = [
            ["📥 Xizmatlar", "ℹ️ Yordam"],
            ["📞 Aloqa"]
        ]

        reply_markup = ReplyKeyboardMarkup(
            keyboard,
            resize_keyboard=True
        )

        await update.message.reply_text(
            "🏠 Asosiy menyu",
            reply_markup=reply_markup
        )

    elif text == "ℹ️ Yordam":
        await update.message.reply_text(
            "ℹ️ Assalomu alaykum!\n\nBu bot orqali Telegram Premium va PUBG Mobile UC xizmatlaridan foydalanishingiz mumkin."
        )

    elif text == "📞 Aloqa":
        await update.message.reply_text(
            "📞 Admin: @allaberganovxorazmiy"
        )

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT, buttons))

print("Bot ishga tushdi...")
app.run_polling()