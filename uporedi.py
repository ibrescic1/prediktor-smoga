import pandas as pd
import time
from datetime import date, timedelta

from prognoza import pitaj, STANICE

prognoze = pd.read_csv("data/prognoze.csv")
print("Prije:", len(prognoze))

prognoze = prognoze.drop_duplicates(subset=["stanica", "sat_utc", "h"])
print("Poslije:", len(prognoze))

danas = date.today()
od = danas - timedelta(days=25)

dijelovi = []
for naziv in STANICE:
    sid = STANICE[naziv][0]
    podaci = pitaj(
        "https://zrak.fhmzbih.gov.ba/rest/export/json",
        {
            "station": sid,
            "pollutant": 379,
            "aqdata_type": 0,
            "begin_date": f"{od:%d.%m.%Y}.",
            "end_date": f"{danas:%d.%m.%Y}.",
        },
    )
    tabela = pd.DataFrame(podaci)
    tabela = tabela[tabela["validity"] == "Valid"]
    tabela["sat_utc"] = pd.to_datetime(tabela["time"]).dt.tz_localize("Europe/Sarajevo").dt.tz_convert("UTC")
    tabela["stanica"] = naziv
    tabela["bilo"] = tabela["value"]
    dijelovi.append(tabela[["stanica", "sat_utc", "bilo"]])
    time.sleep(1)

mjerenja = pd.concat(dijelovi)
print("Mjerenja:", len(mjerenja))
print(mjerenja.tail(3))

prognoze["sat_utc"] = pd.to_datetime(prognoze["sat_utc"])

spojeno = prognoze.merge(mjerenja, on=["stanica", "sat_utc"])
spojeno["greska"] = (spojeno["pm25"] - spojeno["bilo"]).abs()

print("Spojeno:", len(spojeno))
print("MAE:", spojeno["greska"].mean().round(1))
print(spojeno.groupby("stanica")["greska"].mean().round(1))
print(spojeno[["stanica", "vrijeme", "h", "pm25", "bilo", "greska"]].tail(3))