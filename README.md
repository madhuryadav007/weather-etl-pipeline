# Weather ETL Pipeline

A data engineering project that automatically pulls live weather data 
from 5 Indian cities every hour and stores it in a SQLite database.

## What it does

- **Extracts** real-time weather data from Open-Meteo API (no API key needed)
- **Transforms** raw JSON response into a clean structured record
- **Loads** data into SQLite database — appending every hour
- **Schedules** automatic runs every hour using the schedule library
- Logs every step with timestamps to terminal and log file

## Tech stack

- Python 3.11
- Requests — API calls
- Pandas — data transformation
- SQLite3 — database storage
- Schedule — automated pipeline runs
- SQLAlchemy — database connection management

## Project structure

weather-etl-pipeline/
├── src/
│   └── pipeline.py     ← main ETL script
├── output/
│   └── weather.db      ← SQLite database (auto-created)
├── pipeline.log        ← auto-generated run logs
├── requirements.txt
└── README.md

## How to run

```bash
# 1. Clone the repo
git clone https://github.com/yourusername/weather-etl-pipeline.git
cd weather-etl-pipeline

# 2. Create and activate virtual environment
python -m venv venv
source venv/Scripts/activate   # Windows Git Bash
source venv/bin/activate       # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the pipeline
python src/pipeline.py
```

## Sample output
2026-05-11 14:18:46 | INFO | === Pipeline run started ===
2026-05-11 14:18:47 | INFO | Fetching weather for Delhi...
2026-05-11 14:18:47 | INFO | API response received for Delhi
2026-05-11 14:18:47 | INFO | Transformed data for Delhi: 38.2°C
...
2026-05-11 14:18:50 | INFO | Loaded 5 records into weather.db
2026-05-11 14:18:50 | INFO | === Pipeline completed in 4.26s ===
--- LATEST WEATHER READINGS ---
city  temperature  windspeed  weathercode  is_day  fetched_at
Delhi         38.2        4.2            0    True   2026-05-11 14:18:47
Mumbai         36.3       19.7            1    True   2026-05-11 14:18:48
Bangalore         35.0       14.6            2    True   2026-05-11 14:18:49
Chennai         32.5       12.5            3    True   2026-05-11 14:18:49
Kolkata         30.5        8.1            1    True   2026-05-11 14:18:50

## Key concepts demonstrated

| Concept | Implementation |
|---------|---------------|
| REST API integration | Open-Meteo API with requests library |
| Error handling | try/except per city — one failure won't stop others |
| Incremental loading | if_exists='append' builds historical record |
| Automated scheduling | schedule library runs pipeline every hour |
| Logging | Timestamps to both terminal and log file |

## Cities tracked

| City | Latitude | Longitude |
|------|----------|-----------|
| Delhi | 28.6139 | 77.2090 |
| Mumbai | 19.0760 | 72.8777 |
| Bangalore | 12.9716 | 77.5946 |
| Chennai | 13.0827 | 80.2707 |
| Kolkata | 22.5726 | 88.3639 |

## Key concepts demonstrated

| Concept | Implementation |
|---------|---------------|
| REST API integration | Open-Meteo API with requests library |
| Error handling | try/except per city — one failure won't stop others |
| Incremental loading | if_exists='append' builds historical record |
| Automated scheduling | schedule library runs pipeline every hour |
| Logging | Timestamps to both terminal and log file |

## Cities tracked

| City | Latitude | Longitude |
|------|----------|-----------|
| Delhi | 28.6139 | 77.2090 |
| Mumbai | 19.0760 | 72.8777 |
| Bangalore | 12.9716 | 77.5946 |
| Chennai | 13.0827 | 80.2707 |
| Kolkata | 22.5726 | 88.3639 |