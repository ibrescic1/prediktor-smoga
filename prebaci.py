import pandas as pd

from baza import upisi_cams, upisi_prognoze

prognoze = pd.read_csv("data/prognoze.csv")
print("U CSV-u:", len(prognoze))
print("Upisano:", upisi_prognoze(prognoze))

cams = pd.read_csv("data/cams_prognoze.csv")
print("CAMS u CSV-u:", len(cams))
print("CAMS upisano:", upisi_cams(cams))