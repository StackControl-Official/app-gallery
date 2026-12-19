# PostgreSQL

Bewaart de gegevens van je eigen programma's: klanten, bestellingen, artikelen. Kies deze als een programma om
PostgreSQL vraagt, of als je iets nieuws begint en geen voorkeur hebt.

## Gebruiken vanuit een andere app

Vul deze instellingen in bij de app die het nodig heeft:

```text
Adres      orders-db.internal
Poort      5432
Database   app
Gebruiker  app
```

Voeg daar voor het wachtwoord een geheim toe en kies dat van deze app. Niemand hoeft het over te typen.

## Goed om te weten

- Houd de database dicht voor het internet. Alleen je eigen apps en servers hebben die nodig.
- Een nieuwe hoofdversie kan de map van de vorige niet lezen. Maak eerst een kopie en zet die in een nieuwe app.
- Er is geen automatische kopie van de map. Maak een kopie met `pg_dump` en bewaar die ergens anders.

## Meer

- [Documentatie van PostgreSQL](https://www.postgresql.org/docs/) (Engels)
