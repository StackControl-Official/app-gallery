# Grafana

Maakt grafieken en meters van je gegevens en zet ze bij elkaar op een dashboard. Kies deze om te laten zien wat je
sensoren hebben gemeten, of hoe het met je eigen programma gaat.

## Zodra die online staat

Open het adres en meld je aan. Voeg bij *Connections*, *Data sources* toe waar je gegevens staan. Kies voor InfluxDB uit deze
galerij *Flux* als taal en vul in:

```text
URL           http://influxdb.internal:8086
Organization  school
Bucket        measurements
```

Het token is het token dat je voor InfluxDB koos. PostgreSQL en MariaDB werken ook, met hun eigen adres en wachtwoord.

## Goed om te weten

- Je wachtwoord verander je in Grafana zelf, bij je profiel. Wat je hier kiest, telt alleen bij de eerste start.
- Voeg de anderen van je team toe in Grafana. Zonder jou kan niemand een account maken.
- Er is geen automatische kopie van de map. Bewaar een dashboard dat je niet kwijt wilt met *Export*.
- Zolang het adres met `http://` begint, kunnen anderen op hetzelfde netwerk meelezen. Gebruik geen wachtwoord dat je
  ook ergens anders gebruikt.

## Meer

- [Documentatie van Grafana](https://grafana.com/docs/grafana/latest/) (Engels)
