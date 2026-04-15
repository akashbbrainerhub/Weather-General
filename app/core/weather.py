from datetime import datetime

import requests
import os
from app.models.weather import WeatherHistory

API_KEY = os.getenv("WEATHER_API_KEY")

def fetch_weather(city: str):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if response.status_code != 200:
        raise Exception(f"Weather API Error: {data}")

    return {
        "city": data["name"],
        "country": data["sys"]["country"],

        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "temp_min": data["main"]["temp_min"],
        "temp_max": data["main"]["temp_max"],

        "weather_type": data["weather"][0]["main"],
        "description": data["weather"][0]["description"],

        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],

        "wind_speed": data["wind"]["speed"],
        "clouds": data["clouds"]["all"],

        "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]),
        "sunset": datetime.fromtimestamp(data["sys"]["sunset"]),
    }
    
def fetch_forecast(city: str):
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
    return requests.get(url).json()


def save_weather(db, data, user_id: str):
    db_data = {
        "user_id": user_id,
        "city": data["city"],
        "temperature": data["temperature"],
        "weather_type": data["weather_type"],
        "humidity": data["humidity"],
        "feels_like": data.get("feels_like"),
        "pressure": data.get("pressure"),
        "wind_speed": data.get("wind_speed"),
        "clouds": data.get("clouds"),
        "description": data.get("description"),
    }

    weather = WeatherHistory(**db_data)
    db.add(weather)
    db.commit()
    db.refresh(weather)
    return weather