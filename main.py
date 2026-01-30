import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from dotenv import find_dotenv, load_dotenv

from Handlers.start import router as start_router
from Handlers.help import router as help_router
from Handlers.cats import router as cats_router
from Handlers.weather import router as weather_router

load_dotenv(find_dotenv())

bot = Bot(token=os.getenv('TOKEN'))
dp = Dispatcher()

dp.include_router(start_router)
dp.include_router(help_router)
dp.include_router(cats_router)
dp.include_router(weather_router)

async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
    bot.delete_webhook(drop_pending_updates=True)
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Goodbye!')