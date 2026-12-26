import pandas as pd

r = pd.read_csv("data/rezultati.csv")
r["razlika"] = r["prognoza"] - r["pm25"]
r["nivo"] = pd.cut(r["pm25"], [0, 25, 50, 100, 200, 1000])

print(r.groupby("nivo", observed=True)[["razlika", "greska_model", "greska_sada"]].mean().round(1))