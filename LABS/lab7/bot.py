import asyncio
import sys
from getpass import getpass
from telegram import InlineKeyboardButton as Button, InlineKeyboardMarkup
from telegram.ext import Application, CallbackQueryHandler, CommandHandler

FIGURES = {
    "square": ("Квадрат", "S = a². При a = 2 площадь равна 4."),
    "circle": ("Круг", "S = πr². При r = 2 площадь примерно 12,57."),
    "rect": ("Прямоугольник", "S = ab. При a = 2 и b = 3 площадь равна 6.")
}
MENU = InlineKeyboardMarkup([
    [Button(name, callback_data=key)] for key, (name, _) in FIGURES.items()
] + [[Button("Закрыть", callback_data="close")]])
BACK = InlineKeyboardMarkup([[Button("Назад", callback_data="menu")]])
PROMPT = "Выбери фигуру, чтобы увидеть формулу площади."


async def start(update, context):
    await update.message.reply_text(PROMPT, reply_markup=MENU)


async def answer(update, context):
    query = update.callback_query
    await query.answer()
    key = query.data
    if key in FIGURES:
        name, formula = FIGURES[key]
        await query.edit_message_text(name + "\n" + formula, reply_markup=BACK)
    elif key == "close":
        await query.edit_message_text("Меню закрыто. Открыть снова — /start")
    else:
        await query.edit_message_text(PROMPT, reply_markup=MENU)


async def demo():
    from types import SimpleNamespace
    from unittest.mock import AsyncMock
    update = SimpleNamespace(message=AsyncMock(), callback_query=AsyncMock())
    await start(update, None)
    print(update.message.reply_text.call_args.args[0])
    query = update.callback_query
    for key in (*FIGURES, "menu", "close"):
        query.data = key
        await answer(update, None)
        print(query.edit_message_text.call_args.args[0])


if __name__ == "__main__":
    if "--live" in sys.argv:
        token = getpass("Токен от BotFather: ").strip()
        app = Application.builder().token(token).build()
        app.add_handler(CommandHandler("start", start))
        app.add_handler(CallbackQueryHandler(answer))
        app.run_polling()
    else:
        asyncio.run(demo())
