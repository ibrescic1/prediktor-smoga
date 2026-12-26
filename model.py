import pandas as pd
from lightgbm import LGBMRegressor
from priprema import napravi_tabelu, ULAZI

rezultati = []
for h in range(1, 25):
    t = napravi_tabelu(h)
    trening = t[(t["sat_utc"] >= "2024-01-19") & (t["sat_utc"] < "2025-10-01")]
    test = t[(t["sat_utc"] >= "2025-10-01") & (t["sat_utc"] < "2026-04-01")]

    model = LGBMRegressor(objective="mae", random_state=0, verbose=-1)
    model.fit(trening[ULAZI], trening["pm25"])

    r = test[["stanica", "sat_utc", "pm25", "sada"]].copy()
    r["h"] = h
    r["prognoza"] = model.predict(test[ULAZI])
    rezultati.append(r)
    print("gotovo", h)

r = pd.concat(rezultati)
r["greska_model"] = (r["pm25"] - r["prognoza"]).abs()
r["greska_sada"] = (r["pm25"] - r["sada"]).abs()

GRESKE = ["greska_sada", "greska_model"]
print(r[GRESKE].mean().round(2))
print(r[r["pm25"] > 50][GRESKE].mean().round(2))
print(r.groupby("h")[GRESKE].mean().round(1))
print(r.groupby("stanica")[GRESKE].mean().round(2))
r.to_csv("data/rezultati.csv", index=False)