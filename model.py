import pandas as pd
from lightgbm import LGBMRegressor

df = pd.read_csv("data/spojeno.csv", parse_dates=["sat_utc"])
df = df.sort_values(["stanica", "sat_utc"])

VRIJEME = [k for k in df.columns if k.endswith("_previous_day1")]
lokalni_sat = df["sat_utc"].dt.tz_convert("Europe/Sarajevo").dt.hour
sati = pd.get_dummies(lokalni_sat, prefix="sat", dtype=float)
df = pd.concat([df, sati], axis=1)
ULAZI = ["sada", "prije_1", "prije_3", "prije_6", "prije_12", "prije_24"] + VRIJEME + list(sati.columns)


def napravi_tabelu(h):
    t = df.copy()
    pm = t.groupby("stanica")["pm25"]
    t["sada"] = pm.shift(h)
    for k in [1, 3, 6, 12, 24]:
        t[f"prije_{k}"] = pm.shift(h + k)
    return t.dropna(subset=["pm25"] + ULAZI)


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