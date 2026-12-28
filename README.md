# Prediktor smoga

[English version below](#smog-predictor)

Aplikacija koja predviđa količinu sitnih čestica (PM2.5) u zraku za naredna 24 sata u Sarajevu, Visokom i Kaknju.

**Uživo:** https://prediktor-smoga.onrender.com
(prvo otvaranje može trajati oko minutu, jer besplatni server spava)

## Zašto
Potaknut sve većim problemom u okruženju, odlučio sam se za ovaj projekat, kako bih bolje stekao uvid u faktore koji utiču na kompletnu sliku kvaliteta zraka.  

## Ograničenja
Model podcjenjuje nagle skokove zagađenja. Kad u Visokom pređe 150 µg/m³, prognoza je u prosjeku preniska.

Greške su veće u Kaknju nego na ostalim stanicama. Tamo su elektrana, cementara i rudnik, a model ne zna kada oni rade.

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

## Limitations
The model underestimates sudden pollution spikes. When PM2.5 in Visoko rises above 150 µg/m³, the forecast is too low on average.

Errors are larger in Kakanj than at the other stations. The town has a power plant, a cement factory and a mine, and the model does not know when they are operating.

## Data sources
- Air quality measurements: Federal Hydrometeorological Institute (Federalni hidrometeorološki zavod, FHMZ), https://zrak.fhmzbih.gov.ba
- Weather forecast: Open-Meteo, https://open-meteo.com
- European air quality forecast: Copernicus (CAMS), via Open-Meteo
