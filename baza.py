import os

import psycopg
import pandas as pd
from dotenv import load_dotenv
from psycopg.types.json import Jsonb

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


def zadnja_prognoza(stanica):
    with spoji_se() as veza:
        redovi = veza.execute(
            """
            SELECT sat_utc, h, vrijeme, pm25 FROM prognoze
            WHERE stanica = %s
            ORDER BY sat_utc - h * interval '1 hour' DESC, h
            LIMIT 24
            """,
            [stanica],
        ).fetchall()

    return [{"sat_utc": r[0], "h": r[1], "vrijeme": r[2], "pm25": r[3]} for r in redovi]

def upisi_tacnost(rezultat):
    with spoji_se() as veza:
        veza.execute("INSERT INTO tacnost (rezultat) VALUES (%s)", [Jsonb(rezultat)])


def zadnja_tacnost():
    with spoji_se() as veza:
        red = veza.execute(
            "SELECT rezultat FROM tacnost ORDER BY izracunato_utc DESC LIMIT 1"
        ).fetchone()

    return red[0]

if __name__ == "__main__":
    with spoji_se() as veza:
        broj = veza.execute("SELECT COUNT(*) FROM prognoze").fetchone()[0]
        print("Redova u bazi:", broj)
        print("CAMS:", len(ucitaj_cams()))
