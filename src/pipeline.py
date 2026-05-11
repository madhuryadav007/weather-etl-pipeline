import requests
import pandas as pd
import sqlite3
import schedule
import time
import logging
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s | %(levelname)s | %(message)s',
    handlers=[
        logging.StreamHandler(),
        logging.FileHandler("pipeline.log")
    ]
)

CITIES = {
    "Delhi":     {"lat": 28.6139, "lon": 77.2090},
    "Mumbai":    {"lat": 19.0760, "lon": 72.8777},
    "Bangalore": {"lat": 12.9716, "lon": 77.5946},
    "Chennai":   {"lat": 13.0827, "lon": 80.2707},
    "Kolkata":   {"lat": 22.5726, "lon": 88.3639},
}

def extract(city, lat, lon):
    logging.info(f"Fetching weather for {city}...")
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude":        lat,
        "longitude":       lon,
        "current_weather": True,
        "hourly":          "temperature_2m,precipitation,windspeed_10m"
    }
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    logging.info(f"API response received for {city}")
    return response.json()

def transform(city, data):
    current = data['current_weather']
    record = {
        "city":        city,
        "temperature": current['temperature'],
        "windspeed":   current['windspeed'],
        "weathercode": current['weathercode'],
        "is_day":      bool(current['is_day']),
        "fetched_at":  datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    }
    logging.info(f"Transformed data for {city}: {current['temperature']}°C")
    return record

def load(records):
    conn = sqlite3.connect("output/weather.db")
    df = pd.DataFrame(records)
    df.to_sql("weather_readings", conn,
              if_exists="append",
              index=False)
    conn.close()
    logging.info(f"Loaded {len(records)} records into weather.db")

    print("\n--- LATEST WEATHER READINGS ---")
    print(df.to_string(index=False))

def run_pipeline():
    logging.info("=== Pipeline run started ===")
    start = datetime.now()
    records = []

    for city, coords in CITIES.items():
        try:
            raw    = extract(city, coords['lat'], coords['lon'])
            record = transform(city, raw)
            records.append(record)
        except Exception as e:
            logging.error(f"Failed for {city}: {e}")

    if records:
        load(records)

    duration = (datetime.now() - start).total_seconds()
    logging.info(f"=== Pipeline completed in {duration:.2f}s ===")

schedule.every(1).hours.do(run_pipeline)

if __name__ == "__main__":
    run_pipeline()
    logging.info("Scheduler started — runs every 1 hour")
    while True:
        schedule.run_pending()
        time.sleep(60)