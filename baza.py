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


if __name__ == "__main__":
    with spoji_se() as veza:
        broj = veza.execute("SELECT COUNT(*) FROM prognoze").fetchone()[0]
        print("Redova u bazi:", broj)