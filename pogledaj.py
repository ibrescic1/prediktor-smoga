import pandas as pd

df = pd.read_csv("data/pm_satni.csv", parse_dates=["sat"])
print(df.head())

januar = df[(df["sat"].dt.month == 1) & ((df["sat"].dt.year == 2025) | (df["sat"].dt.year == 2026))]
po_satu = januar.groupby(["stanica", januar["sat"].dt.hour])["pm25"].mean()
print(po_satu.unstack("stanica").round(1))