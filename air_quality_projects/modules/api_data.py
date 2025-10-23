import requests
import pandas as pd
from datetime import datetime, timedelta

def get_air_quality_data(latitude=43.25, longitude=76.95, days=7):
    """
    Загружает данные по температуре и качеству воздуха из Open-Meteo (без API ключа).
    По умолчанию координаты Алматы.
    """

    # Дата диапазон (последние N дней)
    end_date = datetime.utcnow().date()
    start_date = end_date - timedelta(days=days)

    url = "https://air-quality-api.open-meteo.com/v1/air-quality"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "hourly": ["pm10", "pm2_5", "carbon_monoxide", "nitrogen_dioxide", "ozone"]
    }

    response = requests.get(url, params=params)
    data = response.json()

    if "hourly" not in data:
        print("⚠️ Нет данных от Open-Meteo:", data)
        return pd.DataFrame()

    df = pd.DataFrame(data["hourly"])
    df["time"] = pd.to_datetime(df["time"])
    print(f"🔹 Загружено строк: {len(df)}")
    return df
