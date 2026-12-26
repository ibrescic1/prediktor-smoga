"""Preuzima satne podatke o PM2.5 i PM10 sa FHMZ servisa i pravi jedan CSV.

Pokretanje:
    pip install requests pandas
    python preuzmi_podatke.py                    # Sarajevo i Visoko
    python preuzmi_podatke.py --grad sarajevo    # samo Sarajevo
    python preuzmi_podatke.py --grad svi         # plus Zenica i Kakanj

Rezultat: data/pm_satni.csv (sat, stanica, grad, pm10, pm25, izvor_pm10, izvor_pm25)

Pravila servisa: najvise mjesec dana po zahtjevu i najvise jedan zahtjev u pola
sekunde. U aplikaciji se mora vidjeti "Izvor podataka: Federalni
hidrometeoroloski zavod (FHMZ)" uz link na https://zrak.fhmzbih.gov.ba.
"""
import argparse
import json
import time
from calendar import monthrange
from datetime import date
from pathlib import Path

import pandas as pd
import requests

URL = "https://zrak.fhmzbih.gov.ba/rest/export/json"
PAUZA_S = 0.7
POLUTANTI = {"pm25": 379, "pm10": 287}
IZVORNI, VALIDIRANI = 0, 1

# naziv: (id stanice, grad, prva godina s PM2.5 mjerenjima)
STANICE = {
    "Bjelave": (3, "sarajevo", 2022),
    "Ilidza": (13, "sarajevo", 2019),
    "Otoka": (12, "sarajevo", 2023),
    "Vogosca": (27, "sarajevo", 2022),
    "Visoko": (22, "visoko", 2025),
    "Zenica Vranduk": (19, "zenica", 2018),
    "Zenica Brist": (6, "zenica", 2026),
    "Kakanj Centar": (29, "kakanj", 2025),
}


def mjeseci(od_godine, danas):
    for g in range(od_godine, danas.year + 1):
        for m in range(1, 13):
            if (g, m) <= (danas.year, danas.month):
                yield g, m


def preuzmi_mjesec(sesija, stanica, polutant, tip, g, m, danas, kes):
    """Vraca listu mjerenja. Zavrsene mjesece cuva na disku da ih ne trazi ponovo."""
    fajl = kes / f"{stanica}_{polutant}_{tip}_{g}-{m:02d}.json"
    if fajl.exists():
        return json.loads(fajl.read_text())

    kraj = min(date(g, m, monthrange(g, m)[1]), danas)
    parametri = {
        "station": stanica,
        "pollutant": polutant,
        "aqdata_type": tip,
        "begin_date": f"01.{m:02d}.{g}.",
        "end_date": f"{kraj:%d.%m.%Y}.",
    }
    for pokusaj in range(4):
        time.sleep(PAUZA_S)
        try:
            r = sesija.get(URL, params=parametri, timeout=30)
            r.raise_for_status()
            podaci = r.json()
            if not isinstance(podaci, list):
                raise ValueError(f"neocekivan odgovor: {str(podaci)[:200]}")
            break
        except (requests.RequestException, ValueError):
            if pokusaj == 3:
                raise
            time.sleep(2 ** (pokusaj + 1))

    # Podaci iz tekuce i prosle godine se jos dopunjavaju i validiraju.
    if g < danas.year - 1:
        fajl.write_text(json.dumps(podaci))
    return podaci


def u_seriju(podaci):
    """Samo redovi oznaceni kao Valid: i neispravni redovi imaju upisanu vrijednost."""
    dobri = {
        x["time"]: x["value"]
        for x in podaci
        if x.get("validity") == "Valid" and x.get("value") is not None and x["value"] >= 0
    }
    s = pd.Series(dobri, dtype=float)
    s.index = pd.to_datetime(s.index)
    return s


def preuzmi_stanicu(sesija, naziv, danas, kes):
    sid, grad, od = STANICE[naziv]
    kolone = {}
    for ime, pid in POLUTANTI.items():
        dijelovi, izvori = [], []
        for g, m in mjeseci(od, danas):
            val = u_seriju(preuzmi_mjesec(sesija, sid, pid, VALIDIRANI, g, m, danas, kes))
            # Izvorni podaci popunjavaju samo sate koji jos nisu validirani.
            if g >= danas.year - 1:
                izv = u_seriju(preuzmi_mjesec(sesija, sid, pid, IZVORNI, g, m, danas, kes))
                izv = izv[~izv.index.isin(val.index)]
            else:
                izv = pd.Series(dtype=float, index=pd.DatetimeIndex([]))
            for s, oznaka in ((val, "validirani"), (izv, "izvorni")):
                if len(s):
                    dijelovi.append(s)
                    izvori.append(pd.Series(oznaka, index=s.index))
        if dijelovi:
            kolone[ime] = pd.concat(dijelovi)
            kolone[f"izvor_{ime}"] = pd.concat(izvori)
        print(f"  {naziv} {ime}: {sum(map(len, dijelovi))} sati")
    df = pd.DataFrame(kolone).sort_index()
    df = df.reindex(columns=["pm10", "pm25", "izvor_pm10", "izvor_pm25"])
    df.insert(0, "grad", grad)
    df.insert(0, "stanica", naziv)
    df.index.name = "sat"
    return df


def main():
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--grad", nargs="+", default=["sarajevo", "visoko"],
                   choices=["sarajevo", "visoko", "zenica", "kakanj", "svi"])
    p.add_argument("--izlaz", default="data/pm_satni.csv")
    a = p.parse_args()

    izlaz = Path(a.izlaz)
    kes = izlaz.parent / "kes"
    kes.mkdir(parents=True, exist_ok=True)
    danas = date.today()

    sesija = requests.Session()
    svi = []
    for naziv, (_, grad, _) in STANICE.items():
        if "svi" in a.grad or grad in a.grad:
            print(naziv)
            svi.append(preuzmi_stanicu(sesija, naziv, danas, kes))

    # Vremena su lokalna (Europe/Sarajevo): u martu jedan sat nedostaje, a u
    # oktobru servis vraca samo jedan od dva ista sata.
    df = pd.concat(svi)
    df.to_csv(izlaz)
    print(f"\nSacuvano {len(df)} redova u {izlaz}\n")
    print(df.groupby("stanica").agg(
        od=("pm25", lambda s: s.first_valid_index()),
        do=("pm25", lambda s: s.last_valid_index()),
        sati_pm25=("pm25", "count"),
        prosjek_pm25=("pm25", "mean"),
    ).to_string(float_format="%.1f"))


if __name__ == "__main__":
    main()
