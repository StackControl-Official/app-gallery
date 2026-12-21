# InfluxDB

Bewaart metingen met het moment waarop ze zijn gedaan: temperatuur, stroomverbruik, hoe druk het is. Kies deze als je
wilt terugkijken naar wat sensoren of programma's hebben gemeten.

Past goed bij Node-RED, dat hem vult, en Grafana, dat er grafieken van maakt.

## Gebruiken vanuit een andere app

Vul deze instellingen in bij de app die het nodig heeft:

```text
Adres         http://influxdb.internal:8086
Organisatie   school
Bucket        measurements
```

Het token is het token dat je koos. Voeg in Node-RED *node-red-contrib-influxdb* toe met *Manage palette* en kies versie 2.0.

## Goed om te weten

- Er is een eigen webpagina. Van buiten kun je die alleen openen als iedereen op internet erbij kan.
- Het token mag alles. Maak op de webpagina een token met minder rechten voor een programma dat je met anderen deelt.
- Alles blijft bewaard tot de map vol is. Op de webpagina stel je in hoe lang een bucket gegevens bewaart.
- Er is geen automatische kopie van de map. Maak een kopie met `influx backup` en bewaar die ergens anders.

## Meer

- [Documentatie van InfluxDB](https://docs.influxdata.com/influxdb/v2/) (Engels)
