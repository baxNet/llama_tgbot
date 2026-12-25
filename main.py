# My task is to create telegram-bot, that whill answer questions
# Бот должен иметь подписки, а также один тестовый запрос
import os
from dotenv import load_dotenv
import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher

from app.handlers import router
from app.small_groq import SmallGroq
from aiogram.client.session.aiohttp import AiohttpSession


load_dotenv()

dp = Dispatcher()

session = AiohttpSession(proxy=os.getenv('PROXY'))

async def main():
    bot = Bot(token=os.getenv('TELEGRAM_BOT_TOKEN'), session=session)
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Бот завершает работу')