import pandas as pd

from baza import upisi_prognoze

prognoze = pd.read_csv("data/prognoze.csv")
print("U CSV-u:", len(prognoze))
print("Upisano:", upisi_prognoze(prognoze))