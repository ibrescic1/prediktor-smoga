import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/spojeno.csv", parse_dates=["sat_utc"])
stanice = ["Bjelave", "Ilidza", "Otoka", "Vogosca", "Visoko"]

slika, grafici = plt.subplots(5, 1, figsize=(12, 10), sharex=True, sharey=True)

for naziv, ax in zip(stanice, grafici):
    jedna = df[df["stanica"] == naziv].set_index("sat_utc")
    dnevno = jedna["pm25"].resample("D").mean()

    ax.plot(dnevno.index, dnevno, color="#2a78d6", linewidth=1)
    ax.fill_between(dnevno.index, 0, 1, where=dnevno.isna(),
                    transform=ax.get_xaxis_transform(), color="#dddddd")
    ax.set_title(naziv, loc="left")
    ax.grid(axis="y", alpha=0.3)
    print(naziv, "dana bez mjerenja:", dnevno.isna().sum())

slika.supylabel("PM2.5, dnevni prosjek (µg/m³)")
slika.suptitle("PM2.5 po stanicama (sivo = nema mjerenja). Izvor podataka: FHMZ")
slika.tight_layout()
slika.savefig("data/pregled.png", dpi=120)
plt.show()