import time
import sys
from pathlib import Path
from spremi_cams import spremi_cams
from baza import upisi_prognoze, upisi_tacnost
from uporedi import izracunaj_tacnost
import pandas as pd
from prognoza import napravi_prognozu, STANICE

FAJL = Path("data/prognoze.csv")

dijelovi = []
greske = 0
for naziv in STANICE:
    try:
        tabela = pd.DataFrame(napravi_prognozu(naziv))
    except Exception as greska:
        print("Preskacem", naziv, repr(greska))
        greske += 1
        continue
    tabela["stanica"] = naziv
    dijelovi.append(tabela)
    time.sleep(1)

if dijelovi:
    sve = pd.concat(dijelovi)
    sve.to_csv(FAJL, mode="a", header=not FAJL.exists(), index=False)
    print("Sacuvano", len(sve), "prognoza")

    try:
        print("U bazu:", upisi_prognoze(sve))
    except Exception as greska:
        print("Baza nije upisana:", repr(greska))
        greske += 1

try:
    spremi_cams()
except Exception as greska:
    print("CAMS nije sacuvan:", repr(greska))
    greske += 1

try:
    upisi_tacnost(izracunaj_tacnost())
    print("Tacnost upisana")
except Exception as greska:
    print("Tacnost nije upisana:", repr(greska))
    greske += 1

if greske:
    sys.exit(1)