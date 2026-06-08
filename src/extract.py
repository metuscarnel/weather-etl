import os

import requests
from dotenv import load_dotenv


load_dotenv()


def get_weather(city):
    api_key = os.getenv("OPENWEATHER_API_KEY")

    if api_key is None:
        raise ValueError("OPENWEATHER_API_KEY introuvable")

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(url, params=params)

    response.raise_for_status()

    return response.json()