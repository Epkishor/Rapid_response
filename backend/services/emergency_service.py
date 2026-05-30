from pathlib import Path
import math

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data" / "emergency_data"


def haversine_km(lat1, lon1, lat2, lon2):
    radius = 6371
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(math.radians(lat1))
        * math.cos(math.radians(lat2))
        * math.sin(dlon / 2) ** 2
    )
    return radius * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def read_csv_file(filename):
    path = DATA_DIR / filename
    if not path.exists():
        return []

    dataframe = pd.read_csv(path)
    dataframe = dataframe.fillna("")
    return dataframe.to_dict(orient="records")


def list_emergency_services():
    return {
        "police_stations": read_csv_file("police_stations_data.csv"),
        "hospitals": read_csv_file("hospital_data.csv"),
        "ambulances": read_csv_file("ambulance_service_data.csv"),
    }


def nearest_services(latitude: float, longitude: float, limit: int = 3):
    services = list_emergency_services()
    result = {}

    for category, rows in services.items():
        ranked = []
        for row in rows:
            try:
                service_lat = float(row.get("Latitude"))
                service_lon = float(row.get("Longitude"))
            except (TypeError, ValueError):
                continue

            item = dict(row)
            item["distance_km"] = round(
                haversine_km(latitude, longitude, service_lat, service_lon), 2
            )
            ranked.append(item)

        result[category] = sorted(ranked, key=lambda item: item["distance_km"])[:limit]

    return result
