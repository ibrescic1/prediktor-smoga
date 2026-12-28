import os

import psycopg
import pandas as pd
from dotenv import load_dotenv

load_dotenv()

def spoji_se():
    adresa = os.environ.get("BAZA_URL")
    if adresa:
        return psycopg.connect(adresa)

    return psycopg.connect(
        host=os.environ.get("BAZA_HOST", "localhost"),
        dbname="smog",
        user="postgres",
        password=os.environ["BAZA_LOZINKA"],
    )

def upisi_prognoze(tabela):
    kolone = ["stanica", "sat_utc", "h", "vrijeme", "pm25"]
    redovi = tabela[kolone].values.tolist()

    with spoji_se() as veza:
        with veza.cursor() as kursor:
            kursor.executemany(
                """
                INSERT INTO prognoze (stanica, sat_utc, h, vrijeme, pm25)
                VALUES (%s, %s, %s, %s, %s)
                ON CONFLICT DO NOTHING
                """,
                redovi
            )
            return kursor.rowcount
        
def ucitaj_prognoze():
    with spoji_se() as veza:
        redovi = veza.execute(
            "SELECT stanica, sat_utc, h, vrijeme, pm25 FROM prognoze"
        ).fetchall()

    tabela = pd.DataFrame(redovi, columns=["stanica", "sat_utc", "h", "vrijeme", "pm25"])
    tabela["sat_utc"] = pd.to_datetime(tabela["sat_utc"], utc=True)
    return tabela      

def upisi_cams(tabela):
    tabela = tabela.rename(columns={"time": "sat_utc"})
    tabela["sat_utc"] = pd.to_datetime(tabela["sat_utc"], utc=True)
    redovi = tabela[["stanica", "sat_utc", "spremljeno_utc", "pm2_5"]].values.tolist()

    with spoji_se() as veza:
        with veza.cursor() as kursor:
            kursor.executemany(
                """
                INSERT INTO cams (stanica, sat_utc, spremljeno_utc, pm25)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT DO NOTHING
                """,
                redovi,
            )
            return kursor.rowcount
        
def ucitaj_cams():
    with spoji_se() as veza:
        redovi = veza.execute(
            "SELECT stanica, sat_utc, spremljeno_utc, pm25 FROM cams"
        ).fetchall()

    tabela = pd.DataFrame(redovi, columns=["stanica", "sat_utc", "spremljeno_utc", "cams"])
    tabela["sat_utc"] = pd.to_datetime(tabela["sat_utc"], utc=True)
    tabela["spremljeno_utc"] = pd.to_datetime(tabela["spremljeno_utc"], utc=True)
    tabela["sat_prognoze"] = tabela["spremljeno_utc"].dt.floor("h")
    return tabela.drop_duplicates(["stanica", "sat_utc", "sat_prognoze"])
        
if __name__ == "__main__":
    with spoji_se() as veza:
        broj = veza.execute("SELECT COUNT(*) FROM prognoze").fetchone()[0]
        print("Redova u bazi:", broj)
        print("CAMS:", len(ucitaj_cams()))