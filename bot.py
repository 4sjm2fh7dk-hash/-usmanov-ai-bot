import os
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters
)
from openai import AsyncOpenAI

client = AsyncOpenAI(
    api_key=os.environ["OPENAI_API_KEY"]
)

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message

    if not message or not message.text:
        return

    try:
        response = await client.responses.create(
            model="gpt-4.1-mini",
            instructions=(
                "Sen do'stona AI yordamchisan. "
                "Odamning tilida javob ber. "
                "O'zbek, rus, turk va ingliz tillarini bil. "
                "Qisqa, tabiiy va tushunarli yoz. "
                "O'zingni AI yordamchi deb tanishtir."
            ),
            input=message.text
        )

        await message.reply_text(response.output_text)

    except Exception:
        await message.reply_text(
            "Kechirasiz, hozir javob berishda muammo yuz berdi."
        )

def main():
    app = Application.builder().token(
        os.environ["TELEGRAM_BOT_TOKEN"]
    ).build()

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND & filters.ChatType.PRIVATE,
            reply
        )
    )

    app.run_polling()

if __name__ == "__main__":
    main()
