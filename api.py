from fastapi import FastAPI, HTTPException
from prognoza import napravi_prognozu, STANICE
from uporedi import izracunaj_tacnost
app = FastAPI()


@app.get("/")
def pocetna():
    return {"poruka": "Prediktor smoga radi"}


@app.get("/prognoza/{stanica}")
def prognoza(stanica):
    if stanica not in STANICE:
        raise HTTPException(status_code=404, detail="Nepoznata stanica")
    return {"stanica": stanica, "prognoza": napravi_prognozu(stanica)}

@app.get("/tacnost")
def tacnost():
    return izracunaj_tacnost()