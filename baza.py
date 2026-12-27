import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


def spoji_se():
    return psycopg.connect(
        host="localhost",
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
        
if __name__ == "__main__":
    with spoji_se() as veza:
        broj = veza.execute("SELECT COUNT(*) FROM prognoze").fetchone()[0]
        print("Redova u bazi:", broj)