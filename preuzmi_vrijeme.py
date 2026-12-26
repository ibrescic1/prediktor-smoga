import pandas as pd
import requests
import time

URL = "https://previous-runs-api.open-meteo.com/v1/forecast"

VARIJABLE = [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "wind_direction_10m",
    "surface_pressure",
    "precipitation",
    "cloud_cover",
]

STANICE = {
    "Bjelave": (43.8675, 18.4231),
    "Ilidza": (43.8301, 18.3111),
    "Otoka": (43.8484, 18.3637),
    "Vogosca": (43.9000, 18.3420),
    "Visoko": (43.9900, 18.1800),
}

def preuzmi(naziv):
    sirina, duzina = STANICE[naziv]
    parametri = {
        "latitude": sirina,
        "longitude": duzina,
        "start_date": "2024-01-01",
        "end_date": "2026-12-26",
        "hourly": ",".join(v + "_previous_day1" for v in VARIJABLE),
    }

    for pokusaj in range(4):
        try:
            r = requests.get(URL, params=parametri, timeout=120)
            break
        except (requests.ConnectionError, requests.Timeout):
            if pokusaj == 3:
                raise
        print("  veza pukla, pokusavam ponovo")
        time.sleep(5)
    r.raise_for_status()
    podaci = r.json()

    df = pd.DataFrame(podaci["hourly"])

    df["stanica"] = naziv
    return df

dijelovi = []
for naziv in STANICE:
    print(naziv)
    dijelovi.append(preuzmi(naziv))

svi = pd.concat(dijelovi)
print(svi.shape)
print(svi.groupby("stanica")["temperature_2m_previous_day1"].mean().round(2))
svi.to_csv("data/vrijeme_satno.csv", index=False)
print("Sacuvano")