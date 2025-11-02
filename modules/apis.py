# modules/apis.py
import wikipedia
import requests
import os

def wiki_summary(query: str, sentences=2):
    try:
        res = wikipedia.summary(query, sentences=sentences)
        return res
    except Exception as e:
        print("Wikipedia error:", e)
        return ""

def get_weather(city: str):
    """
    Uses OpenWeatherMap API. Requires OPENWEATHER_API_KEY env var.
    """
    key = os.getenv("OPENWEATHER_API_KEY")
    if not key:
        print("OPENWEATHER_API_KEY not set.")
        return None
    try:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}&units=metric"
        r = requests.get(url, timeout=6)
        data = r.json()
        if data.get("cod") != 200:
            return f"Couldn't find weather for {city}."
        temp = data["main"]["temp"]
        desc = data["weather"][0]["description"]
        return f"The temperature in {city} is {temp}°C with {desc}."
    except Exception as e:
        print("Weather API error:", e)
        return None
