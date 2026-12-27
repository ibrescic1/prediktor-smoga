import time
from pathlib import Path
from spremi_cams import spremi_cams
from baza import upisi_prognoze

import pandas as pd
from prognoza import napravi_prognozu, STANICE

FAJL = Path("data/prognoze.csv")

dijelovi = []
for naziv in STANICE:
    try:
        tabela = pd.DataFrame(napravi_prognozu(naziv))
    except Exception as greska:
        print("Preskacem", naziv, repr(greska))
        continue
    tabela["stanica"] = naziv
    dijelovi.append(tabela)
    time.sleep(1)

sve = pd.concat(dijelovi)
sve.to_csv(FAJL, mode="a", header=not FAJL.exists(), index=False)
print("Sacuvano", len(sve), "prognoza")

try:
    print("U bazu:", upisi_prognoze(sve))
except Exception as greska:
    print("Baza nije upisana:", repr(greska))

try:
    spremi_cams()
except Exception as greska:
    print("CAMS nije sacuvan:", repr(greska))