from pathlib import Path

import pandas as pd
from prognoza import pitaj, STANICE
from baza import upisi_cams

FAJL = Path("data/cams_prognoze.csv")


def spremi_cams():
    sirine = []
    duzine = []
    for sid, sirina, duzina in STANICE.values():
        sirine.append(str(sirina))
        duzine.append(str(duzina))

    odgovori = pitaj(
        "https://air-quality-api.open-meteo.com/v1/air-quality",
        {
            "latitude": ",".join(sirine),
            "longitude": ",".join(duzine),
            "hourly": "pm2_5",
            "domains": "cams_europe",
            "forecast_hours": 25,
        },
    )

    dijelovi = []
    for naziv, podaci in zip(STANICE, odgovori):
        tabela = pd.DataFrame(podaci["hourly"])
        tabela["stanica"] = naziv
        tabela["spremljeno_utc"] = pd.Timestamp.now(tz="UTC").floor("h")
        dijelovi.append(tabela)

    sve = pd.concat(dijelovi)
    sve.to_csv(FAJL, mode="a", header=not FAJL.exists(), index=False)
    print("Sacuvano", len(sve), "CAMS prognoza")
    print("CAMS u bazu:", upisi_cams(sve))


if __name__ == "__main__":
    spremi_cams()