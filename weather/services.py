import requests
from decouple import config

API_KEY = config('OPENWEATHER_API_KEY')


def get_weather(city):

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}&appid={API_KEY}&units=metric"
    )

    response = requests.get(url, timeout=10)

    return response.json()