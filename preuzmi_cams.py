import pandas as pd
import requests
import time

URL = "https://air-quality-api.open-meteo.com/v1/air-quality"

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
        "start_date": "2025-10-01",
        "end_date": "2026-03-31",
        "hourly": "pm2_5",
        "domains": "cams_europe",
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
print(svi.groupby("stanica")["pm2_5"].mean().round(2))
svi.to_csv("data/cams_satno.csv", index=False)
print("Sacuvano")