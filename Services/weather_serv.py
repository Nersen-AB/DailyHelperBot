import aiohttp
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('WEATHER_API_KEY')
URL = 'https://api.openweathermap.org/data/2.5/weather'

async def get_weather(city: str) -> dict | None:
    parameters = {
    'APPID': API_KEY,
    'q': city,
    'units': 'metric',
    'lang': 'eng',
    }
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(URL, params=parameters) as response:
                if response.status != 200:
                    return None
                return await response.json()
    except aiohttp.ClientError:
        return None

def format_weather(data: dict) -> str:
    city = data["name"]
    temp = data["main"]["temp"]
    feels = data["main"]["feels_like"]
    description = data["weather"][0]["description"]
    wind = data["wind"]["speed"]

    return (
        f"Weather in {city}\n"
        f"Temperature: {temp}°C\n"
        f"Feels like: {feels}°C\n"
        f"Wind: {wind} m/s\n"
        f"{description.capitalize()}"
    )