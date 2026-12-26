import pandas as pd

df = pd.read_csv("data/spojeno.csv", parse_dates=["sat_utc"])
tabela = df.pivot(index="sat_utc", columns="stanica", values="pm25")
test = (tabela.index >= "2025-10-01") & (tabela.index < "2026-04-01")

prognoza = tabela.shift(24)
greska = (tabela - prognoza).abs()[test]
print("kao jucer:", round(greska.stack().mean(), 2))
print(greska.mean().round(2))

for h in [1, 3, 6, 12, 24]:
    prognoza = tabela.shift(h)
    greska = (tabela - prognoza).abs()[test]
    print(f"kao prije {h}h:", round(greska.stack().mean(), 2))
    print(greska.mean().round(2))

sve = []
for h in range(1, 25):
    prognoza =  tabela.shift(h)
    greska = (tabela - prognoza).abs()[test]
    sve.append(greska)

sve = pd.concat(sve)
print("kao sada, prosjek 1-24h:", round(sve.stack().mean(), 2))

zagadjeno = tabela[test] > 50
greska = (tabela - tabela.shift(24)).abs()[test]
print("kao jucer, zagadjeni sati:", round(greska[zagadjeno].stack().mean(), 2))

cams = pd.read_csv("data/cams_satno.csv", parse_dates=["time"])
cams["sat_utc"] = cams["time"].dt.tz_localize("UTC")
cams = cams.pivot(index="sat_utc", columns="stanica", values="pm2_5")

greska = (tabela - cams).abs()[test]
print("CAMS:", round(greska.stack().mean(), 2))
print("CAMS, zagadjeni sati:", round(greska[zagadjeno].stack().mean(), 2))