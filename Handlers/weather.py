from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from Keyboard.reply import main

from Services.weather_serv import get_weather, format_weather

router = Router()

class WeatherState(StatesGroup):
    waiting_for_city = State()

@router.message(Command("weather"))
@router.message(F.text == '⛅️Weather')
async def cmd_weather(message: Message, state: FSMContext):
    await message.answer("🌍 Write the city name:")
    await state.set_state(WeatherState.waiting_for_city)

@router.message(WeatherState.waiting_for_city)
async def process_city(message: Message, state: FSMContext):
    data = await get_weather(message.text)
    if data is None:
        await message.answer('Не вдалося отримати погоду')
    else:
        await message.answer(f'{format_weather(data)}',reply_markup=main)
    await state.clear()