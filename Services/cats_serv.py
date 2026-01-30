import aiohttp

CAT_API_URL = "https://api.thecatapi.com/v1/images/search"

async def get_random_cat() -> str | None:
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(CAT_API_URL) as response:
                if response.status != 200:
                    return None
                data = await response.json()
                return data[0]["url"]
    except aiohttp.ClientError:
        return None
