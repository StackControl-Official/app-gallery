# MariaDB

Bewaart de gegevens van websites en programma's die voor MySQL of MariaDB zijn gemaakt, zoals veel webwinkels en
oudere sites.

Begin je met WordPress? Kies dan WordPress: de database zit erbij.

## Gebruiken vanuit een andere app

Vul deze instellingen in bij de app die het nodig heeft:

```text
Adres      orders-db.internal
Poort      3306
Database   app
Gebruiker  app
```

Voeg daar voor het wachtwoord een geheim toe en kies dat van deze app. Niemand hoeft het over te typen.

## Goed om te weten

- Houd de database dicht voor het internet. Alleen je eigen apps en servers hebben die nodig.
- Een programma dat om MySQL vraagt, werkt er meestal ook mee. Kijk wat de maker zegt.
- Er is geen automatische kopie van de map. Maak een kopie met `mariadb-dump` en bewaar die ergens anders.

## Meer

- [Documentatie van MariaDB](https://mariadb.com/docs/) (Engels)
