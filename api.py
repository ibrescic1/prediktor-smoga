from fastapi import FastAPI
from prognoza import napravi_prognozu

app = FastAPI()


@app.get("/")
def pocetna():
    return {"poruka": "Prediktor smoga radi"}


@app.get("/prognoza/visoko")
def prognoza_visoko():
    return {"stanica": "Visoko", "prognoza": napravi_prognozu()}