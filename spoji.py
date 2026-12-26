import pandas as pd

pm = pd.read_csv("data/pm_satni.csv", parse_dates=["sat"])
vrijeme = pd.read_csv("data/vrijeme_satno.csv", parse_dates=["time"])

lokalno = pm["sat"].dt.tz_localize("Europe/Sarajevo", ambiguous="NaT")
pm["sat_utc"] = lokalno.dt.tz_convert("UTC")
pm = pm.dropna(subset=["sat_utc"])

vrijeme["sat_utc"] = vrijeme["time"].dt.tz_localize("UTC")
spojeno = vrijeme.merge(pm, on=["stanica", "sat_utc"], how="left")
print(spojeno.shape)
print(spojeno["pm25"].count())
spojeno.to_csv("data/spojeno.csv", index=False)
print("Sacuvano")