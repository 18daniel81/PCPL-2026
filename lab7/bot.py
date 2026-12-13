import asyncio
import sys
from getpass import getpass
from telegram import ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters

FORMULAS = {
    "Квадрат": "S = a². При a = 2 площадь равна 4.",
    "Круг": "S = πr². При r = 2 площадь примерно 12,57.",
    "Прямоугольник": "S = ab. При a = 2 и b = 3 площадь равна 6."
}
KEYBOARD = ReplyKeyboardMarkup([list(FORMULAS)], resize_keyboard=True)


async def start(update, context):
    await update.message.reply_text("Выбери фигуру", reply_markup=KEYBOARD)


async def answer(update, context):
    text = FORMULAS.get(update.message.text, "Нажми кнопку с названием фигуры")
    await update.message.reply_text(text, reply_markup=KEYBOARD)


async def demo():
    from types import SimpleNamespace
    from unittest.mock import AsyncMock
    message = SimpleNamespace(reply_text=AsyncMock())
    update = SimpleNamespace(message=message)
    await start(update, None)
    print(message.reply_text.call_args.args[0])
    for name in [*FORMULAS, "?"]:
        message.text = name
        await answer(update, None)
        print(name, "→", message.reply_text.call_args.args[0])


if __name__ == "__main__":
    if "--live" in sys.argv:
        token = getpass("Токен от BotFather: ").strip()
        app = Application.builder().token(token).build()
        app.add_handler(CommandHandler("start", start))
        app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, answer))
        app.run_polling()
    else:
        asyncio.run(demo())
