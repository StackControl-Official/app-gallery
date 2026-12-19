# Valkey

Maakt een website of programma sneller door antwoorden even te onthouden. Kies deze als een programma om Redis
vraagt: de meeste werken ook met Valkey.

Gebruik het alleen voor wat opnieuw gemaakt kan worden. Het bewaart niets: na een herstart begint het leeg.

## Gebruiken vanuit een andere app

Vul deze instellingen in bij de app die het nodig heeft:

```text
Adres  shop-cache.internal
Poort  6379
```

Voeg daar voor het wachtwoord een geheim toe en kies dat van deze app. Niemand hoeft het over te typen.

## Goed om te weten

- Er is geen gebruikersnaam. Vraagt een programma er toch om, gebruik dan `default`.
- Is het geheugen vol, dan verdwijnt wat het langst niet is gebruikt. Je kunt ook nieuwe gegevens laten weigeren.

## Meer

- [Documentatie van Valkey](https://valkey.io/topics/) (Engels)
