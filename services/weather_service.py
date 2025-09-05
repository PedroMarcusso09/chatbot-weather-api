import os
import requests
from dotenv import load_dotenv
from utils.text_utils import normalize_text
from datetime import datetime, timedelta

load_dotenv()

OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY")

def get_weather_forecast(city: str, day: str) -> str:
    city = normalize_text(city)
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={OPENWEATHER_API_KEY}&units=metric&lang=pt_br"
    data = requests.get(url).json()

    if "list" not in data:
        return f"Não consegui encontrar a previsão para {city}."

    target_date = datetime.utcnow().date() if day == "hoje" else (datetime.utcnow().date() + timedelta(days=1))

    temps = []
    for entry in data["list"]:
        entry_date = datetime.utcfromtimestamp(entry["dt"]).date()
        if entry_date == target_date:
            temps.append(entry["main"]["temp_min"])
            temps.append(entry["main"]["temp_max"])

    if not temps:
        return f"Não encontrei previsão para {city} {day}."

    return f"A previsão do tempo em {city} {day} é de mínima {min(temps)} e máxima {max(temps)} graus."
