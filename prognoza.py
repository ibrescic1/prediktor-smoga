from datetime import date, timedelta

import pandas as pd
import requests
import joblib

VARIJABLE = [
    "temperature_2m",
    "relative_humidity_2m",
    "wind_speed_10m",
    "wind_direction_10m",
    "surface_pressure",
    "precipitation",
    "cloud_cover",
]
spremljeno = joblib.load("data/modeli.joblib")

STANICE = {
    "bjelave": (3, 43.8675, 18.4231),
    "ilidza": (13, 43.8301, 18.3111),
    "otoka": (12, 43.8484, 18.3637),
    "vogosca": (27, 43.9000, 18.3420),
    "visoko": (22, 43.9900, 18.1800),
}
def napravi_prognozu(naziv):
    sid, sirina, duzina = STANICE[naziv]
    danas = date.today()
    od = danas - timedelta(days=3)

    odgovor = requests.get(
        "https://zrak.fhmzbih.gov.ba/rest/export/json",
        params={
            "station": sid,
            "pollutant": 379,
            "aqdata_type": 0,
            "begin_date": f"{od:%d.%m.%Y}.",
            "end_date": f"{danas:%d.%m.%Y}.",
        },
        timeout=30,
    )
    odgovor.raise_for_status()

    mjerenja = pd.DataFrame(odgovor.json())
    mjerenja = mjerenja[mjerenja["validity"] == "Valid"]


    odgovor = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": sirina, 
            "longitude": duzina,
            "hourly": ",".join(VARIJABLE),
            "forecast_days": 3,
        },
        timeout=60,
    )
    odgovor.raise_for_status()

    vrijeme = pd.DataFrame(odgovor.json()["hourly"])

    mjerenja["time"] = pd.to_datetime(mjerenja["time"]).dt.tz_localize("Europe/Sarajevo").dt.tz_convert("UTC")
    zrak = mjerenja.set_index("time")["value"]

    vrijeme["time"] = pd.to_datetime(vrijeme["time"]).dt.tz_localize("UTC")
    vrijeme = vrijeme.set_index("time")

    sada = zrak.index[-1]

    rezultat = []
    for h in range(1, 25):
        cilj = sada + timedelta(hours=h)
        lokalno = cilj.tz_convert("Europe/Sarajevo")

        red = {"sada": zrak[sada]}
        for k in [1, 3, 6, 12, 24]:
            red[f"prije_{k}"] = zrak[sada - timedelta(hours=k)]
        for v in VARIJABLE:
            red[v + "_previous_day1"] = vrijeme.loc[cilj, v]
        for s in range(24):
            red[f"sat_{s}"] = float(s == lokalno.hour)

        ulaz = pd.DataFrame([red])[spremljeno["ulazi"]]
        prognoza = spremljeno["modeli"][h].predict(ulaz)[0]
        rezultat.append({"vrijeme": lokalno.strftime("%d.%m. %H:%M"), "pm25": round(prognoza)})
    return rezultat