import time
from pathlib import Path

import pandas as pd
from prognoza import pitaj, STANICE
from baza import upisi_cams

FAJL = Path("data/cams_prognoze.csv")


def spremi_cams():
    dijelovi = []
    for naziv in STANICE:
        sid, sirina, duzina = STANICE[naziv]
        podaci = pitaj(
            "https://air-quality-api.open-meteo.com/v1/air-quality",
            {
                "latitude": sirina,
                "longitude": duzina,
                "hourly": "pm2_5",
                "domains": "cams_europe",
                "forecast_hours": 25,
            },
        )
        tabela = pd.DataFrame(podaci["hourly"])
        tabela["stanica"] = naziv
        tabela["spremljeno_utc"] = pd.Timestamp.now(tz="UTC").floor("h")        
        dijelovi.append(tabela)
        time.sleep(1)

    sve = pd.concat(dijelovi)
    sve.to_csv(FAJL, mode="a", header=not FAJL.exists(), index=False)
    print("Sacuvano", len(sve), "CAMS prognoza")
    try:
        print("CAMS u bazu:", upisi_cams(sve))
    except Exception as greska:
        print("CAMS nije upisan u bazu:", repr(greska))


if __name__ == "__main__":
    spremi_cams()