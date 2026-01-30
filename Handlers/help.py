from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

router = Router()

@router.message(F.text == '⚙️Options')
@router.message(Command('help'))
async def cmd_help(message: Message):
    await message.answer("I am still developing...\n"
                         "/help - list of available commands\n"
                         "/weather - get weather data\n"
                         "/cats - get a random cute picture of cat")