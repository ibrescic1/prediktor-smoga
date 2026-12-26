import pandas as pd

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