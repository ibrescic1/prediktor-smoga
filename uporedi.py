import pandas as pd
import time
from datetime import date, timedelta
from baza import ucitaj_prognoze, ucitaj_cams

from prognoza import pitaj, STANICE

def izracunaj_tacnost():
    prognoze = ucitaj_prognoze()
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

    spojeno = prognoze.merge(mjerenja, on=["stanica", "sat_utc"])
    spojeno["greska"] = (spojeno["pm25"] - spojeno["bilo"]).abs()

    spojeno["sat_prognoze"] = spojeno["sat_utc"] - pd.to_timedelta(spojeno["h"], unit="h")

    tada = mjerenja.rename(columns={"sat_utc": "sat_prognoze", "bilo": "sada"})
    spojeno = spojeno.merge(tada, on=["stanica", "sat_prognoze"])

    spojeno["greska_sada"] = (spojeno["sada"] - spojeno["bilo"]).abs()

    kljuc = ["stanica", "sat_utc", "sat_prognoze"]
    sa_cams = spojeno.merge(ucitaj_cams()[kljuc + ["cams"]], on=kljuc)
    sa_cams["greska_cams"] = (sa_cams["cams"] - sa_cams["bilo"]).abs()
    po_satima = []

    for od_h, do_h in [(1, 6), (7, 12), (13, 18), (19, 24)]:
        dio = sa_cams[sa_cams["h"].between(od_h, do_h)]
        po_satima.append({
            "sati": f"{od_h}–{do_h}",
            "broj_prognoza": len(dio),
            "model": round(float(dio["greska"].mean()), 1),
            "cams": round(float(dio["greska_cams"].mean()), 1),
        })

    po_stanici = {}
    for naziv, grupa in spojeno.groupby("stanica"):
        sest = grupa[grupa["h"] == 6].sort_values("sat_utc")
        if sest.empty:
            continue
        zadnja = sest.iloc[-1]
        po_stanici[naziv] = {
            "model": round(float(grupa["greska"].mean()), 1),
            "ostaje_kao_sada": round(float(grupa["greska_sada"].mean()), 1),
            "zadnje": {
                "vrijeme": zadnja["vrijeme"],
                "predvidio": int(zadnja["pm25"]),
                "bilo": round(float(zadnja["bilo"]), 1),
            },
    }

    return {
        "broj_prognoza": len(spojeno),
        "model": round(float(spojeno["greska"].mean()), 1),
        "ostaje_kao_sada": round(float(spojeno["greska_sada"].mean()), 1),
        "po_stanici": po_stanici,
        "cams": {
            "broj_prognoza": len(sa_cams),
            "model": round(float(sa_cams["greska"].mean()), 1),
            "cams": round(float(sa_cams["greska_cams"].mean()), 1),
            "po_satima": po_satima
        },
    }   
if __name__ == "__main__":
    print(izracunaj_tacnost())