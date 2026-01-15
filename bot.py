import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import random
import os

TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "⚽ Футбольный аналитический бот\n\n"
        "Доступные команды:\n"
        "• Матчи сегодня\n"
        "• Прогноз дня\n\n"
        "⚠️ Прогнозы носят аналитический характер"
    )

@dp.message(lambda message: "Матчи" in message.text)
async def matches_today(message: types.Message):
    await message.answer(
        "⚽ Матчи сегодня:\n\n"
        "Реал — Севилья\n"
        "Интер — Милан\n"
        "Бавария — Лейпциг"
    )

@dp.message(lambda message: "Прогноз" in message.text)
async def forecast_day(message: types.Message):
    p1 = random.randint(45, 60)
    draw = random.randint(20, 30)
    p2 = 100 - p1 - draw

    await message.answer(
        f"🔥 Прогноз дня\n\n"
        f"⚽ Реал — Севилья\n"
        f"П1: {p1}%\n"
        f"Х: {draw}%\n"
        f"П2: {p2}%\n\n"
        f"📌 Рекомендация: П1\n"
        f"⚠️ Аналитика, не гарантия"
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
