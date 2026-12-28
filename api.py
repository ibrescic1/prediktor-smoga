from fastapi import FastAPI, HTTPException
from prognoza import STANICE
from uporedi import izracunaj_tacnost
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from kes import iz_kesa
from baza import zadnja_prognoza

app = FastAPI()
app.mount("/web", StaticFiles(directory="web"))


@app.get("/")
def pocetna():
    return FileResponse("web/index.html")


@app.get("/prognoza/{stanica}")
def prognoza(stanica):
    if stanica not in STANICE:
        raise HTTPException(status_code=404, detail="Nepoznata stanica")
    return {"stanica": stanica, "prognoza": iz_kesa(stanica, lambda: zadnja_prognoza(stanica))}

@app.get("/tacnost")
def tacnost():
        return iz_kesa("tacnost", izracunaj_tacnost)