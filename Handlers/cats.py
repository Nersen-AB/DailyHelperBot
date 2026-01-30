from aiogram import Router,F
from aiogram.filters import Command
from aiogram.types import Message
from Services.cats_serv import get_random_cat

router = Router()


@router.message(Command("cats"))
@router.message(F.text == '🐈Cats')
async def send_cat(message: Message):
    cat_url = await get_random_cat()
    if not cat_url:
        await message.answer("Oops, I can't find a random cat")
        return

    await message.answer_photo(photo=cat_url)

