# Prediktor smoga

Aplikacija koja predviđa količinu sitnih čestica (PM2.5) u zraku za naredna 24 sata u Sarajevu i Visokom.

**Uživo:** https://prediktor-smoga.onrender.com
(prvo otvaranje može trajati oko minutu, jer besplatni server spava)

## Zašto
Potaknut sve većim problemom u okruženju, odlučio sam se za ovaj projekat, kako bih bolje stekao uvid u faktore koji utiču na kompletnu sliku kvaliteta zraka.  

## Ograničenja
Model podcjenjuje nagle skokove zagađenja. Kad u Visokom pređe 150 µg/m³, prognoza je u prosjeku preniska.

## Izvori podataka
- Izvor podataka: Federalni hidrometeorološki zavod (FHMZ), https://zrak.fhmzbih.gov.ba
- Vremenska prognoza: Open-Meteo, https://open-meteo.com
- Evropska prognoza zraka: Copernicus (CAMS), preko Open-Meteo
