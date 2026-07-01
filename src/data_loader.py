import requests
import pandas as pd
from pathlib import Path
import json
import logging

def download_nasa_power_data(lat: float, lon: float, year: int, output_dir: Path) -> pd.DataFrame:

    filename = f"nasa_power_ws50m_{lat}_{lon}_{year}.csv"
    filepath = output_dir / filename

    if filepath.exists():
        logging.info(f"Loading cached data from {filepath}")
        return pd.read_csv(filepath)

    logging.info(f"Downloading data for Lat: {lat}, Lon: {lon}, Year: {year}")
    
    url = (
        f"https://power.larc.nasa.gov/api/temporal/hourly/point?"
        f"parameters=WS50M&community=RE&longitude={lon}&latitude={lat}"
        f"&start={year}0101&end={year}1231&format=JSON"
    )
    
    response = requests.get(url, timeout=30)
    response.raise_for_status()
    
    data = response.json()
    
    ts_data = data.get("properties", {}).get("parameter", {}).get("WS50M", {})                                  # Extracting time series dictionary
    
    if not ts_data:
        raise ValueError("Failed to parse WS50M data from NASA API response.")

    df = pd.DataFrame(list(ts_data.items()), columns=["timestamp", "WS50M"])
    
    output_dir.mkdir(parents=True, exist_ok=True)
    df.to_csv(filepath, index=False)
    
    return df