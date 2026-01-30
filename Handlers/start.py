from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message
import Keyboard.reply as kb

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer("Welcome to Daily Helper Bot!\n"
                         "/help - list of available commands",
                         reply_markup=kb.main)