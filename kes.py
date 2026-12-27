import time
from threading import Lock

TRAJANJE = 600

zapamceno = {}
brava = Lock()


def iz_kesa(kljuc, funkcija):
    with brava:
        if kljuc in zapamceno:
            kada, rezultat = zapamceno[kljuc]
            if time.time() - kada < TRAJANJE:
                return rezultat

        rezultat = funkcija()
        time.sleep(0.5)
        zapamceno[kljuc] = (time.time(), rezultat)
        return rezultat