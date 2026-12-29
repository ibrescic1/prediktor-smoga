# Prediktor smoga

[English version below](#smog-predictor)

Aplikacija koja predviđa količinu sitnih čestica (PM2.5) u zraku za naredna 24 sata u Sarajevu, Visokom i Kaknju.

**Uživo:** https://prediktor-smoga.onrender.com
(prvo otvaranje može trajati oko minutu, jer besplatni server spava)

## Zašto
Potaknut sve većim problemom u okruženju, odlučio sam se za ovaj projekat, kako bih bolje stekao uvid u faktore koji utiču na kompletnu sliku kvaliteta zraka.  

## Rezultati
Test na zimi 2025/26 (oktobar–mart), koju model nije vidio tokom učenja. Brojevi su prosječna greška (MAE) u µg/m³ za naredna 24 sata, manje je bolje.

| Prognoza | Svi sati | Zagađeni sati (PM2.5 iznad 50) |
|---|---|---|
| **Ovaj model** | **19,2** | **41,2** |
| Ostaje kao sada | 24,9 | 45,0 |
| Isto kao jučer u to vrijeme | 27,0 | 48,1 |
| CAMS (evropska prognoza) | 29,7 | 65,4 |

Test obuhvata Bjelave, Ilidžu, Otoku, Vogošću i Visoko. Kakanj je dodat kasnije. Tačnost uživo, koja se stalno osvježava, prikazana je na stranici.

## Ograničenja
Model podcjenjuje nagle skokove zagađenja. Kad u Visokom pređe 150 µg/m³, prognoza je u prosjeku preniska.

U testu na prošloj zimi greške su bile veće u Kaknju nego na ostalim stanicama. Tamo su elektrana, cementara i rudnik, a model ne zna kada oni rade.

## Izvori podataka
- Izvor podataka: Federalni hidrometeorološki zavod (FHMZ), https://zrak.fhmzbih.gov.ba
- Vremenska prognoza: Open-Meteo, https://open-meteo.com
- Evropska prognoza zraka: Copernicus (CAMS), preko Open-Meteo

---

# Smog Predictor

An app that forecasts fine particulate matter (PM2.5) in the air for the next 24 hours in Sarajevo, Visoko and Kakanj, Bosnia and Herzegovina.

**Live:** https://prediktor-smoga.onrender.com
(the first load can take about a minute, because the free server goes to sleep; the site is in Bosnian)

## Why
Air pollution is a growing problem where I live. I chose this project to better understand the factors that shape overall air quality.

## Results
Tested on winter 2025/26 (October–March), which the model never saw during training. Values are the mean absolute error (MAE) in µg/m³ over the next 24 hours; lower is better.

| Forecast | All hours | Polluted hours (PM2.5 above 50) |
|---|---|---|
| **This model** | **19.2** | **41.2** |
| Stays the same as now | 24.9 | 45.0 |
| Same as yesterday at that hour | 27.0 | 48.1 |
| CAMS (European forecast) | 29.7 | 65.4 |

The test covers Bjelave, Ilidža, Otoka, Vogošća and Visoko. Kakanj was added later. Live accuracy, updated continuously, is shown on the site.

## Limitations
The model underestimates sudden pollution spikes. When PM2.5 in Visoko rises above 150 µg/m³, the forecast is too low on average.

In the test on last winter, errors were larger in Kakanj than at the other stations. The town has a power plant, a cement factory and a mine, and the model does not know when they are operating.

## Data sources
- Air quality measurements: Federal Hydrometeorological Institute (Federalni hidrometeorološki zavod, FHMZ), https://zrak.fhmzbih.gov.ba
- Weather forecast: Open-Meteo, https://open-meteo.com
- European air quality forecast: Copernicus (CAMS), via Open-Meteo
