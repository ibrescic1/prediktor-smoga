import pandas as pd
from sklearn.linear_model import LinearRegression
from lightgbm import LGBMRegressor

df = pd.read_csv("data/spojeno.csv", parse_dates=["sat_utc"])
df = df.sort_values(["stanica", "sat_utc"])

h = 6
pm = df.groupby("stanica")["pm25"]

df["sada"] = pm.shift(h)
for k in [1, 3, 6, 12, 24]:
    df[f"prije_{k}"] = pm.shift(h + k)

print(df[["pm25", "sada", "prije_1", "prije_24"]].corr()["pm25"].round(2))

VRIJEME = [k for k in df.columns if k.endswith("_previous_day1")]

lokalni_sat = df["sat_utc"].dt.tz_convert("Europe/Sarajevo").dt.hour
sati = pd.get_dummies(lokalni_sat, prefix="sat", dtype=float)
df = pd.concat([df, sati], axis=1)
SATI = list(sati.columns)

ULAZI = ["sada", "prije_1", "prije_3", "prije_6", "prije_12", "prije_24"] + VRIJEME + SATI
cisto = df.dropna(subset=["pm25"] + ULAZI)

trening = cisto[(cisto["sat_utc"] >= "2024-01-19") & (cisto["sat_utc"] < "2025-10-01")]
test = cisto[(cisto["sat_utc"] >= "2025-10-01") & (cisto["sat_utc"] < "2026-04-01")]
print("redova:", len(trening), len(test))

model = LinearRegression()
model.fit(trening[ULAZI], trening["pm25"])
prognoza = model.predict(test[ULAZI])

print("model:", round((test["pm25"] - prognoza).abs().mean(), 2))
print("ostaje kao sada:", round((test["pm25"] - test["sada"]).abs().mean(), 2))

stabla = LGBMRegressor(objective="mae", random_state=0, verbose=-1)
stabla.fit(trening[ULAZI], trening["pm25"])
prognoza_stabla = stabla.predict(test[ULAZI])

print("LightGBM:", round((test["pm25"] - prognoza_stabla).abs().mean(), 2))

zagadjeno = test["pm25"] > 50
print("regresija, zagadjeni:", round((test["pm25"] - prognoza)[zagadjeno].abs().mean(), 2))
print("LightGBM, zagadjeni:", round((test["pm25"] - prognoza_stabla)[zagadjeno].abs().mean(), 2))