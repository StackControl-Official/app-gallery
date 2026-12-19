# MongoDB

Bewaart documenten die niet allemaal dezelfde velden hebben. Kies deze als een programma om MongoDB vraagt.

## Gebruiken vanuit een andere app

Vul deze instellingen in bij de app die het nodig heeft:

```text
Adres          orders-db.internal
Poort          27017
Gebruiker      app
Aanmelden bij  admin
```

Voeg daar voor het wachtwoord een geheim toe en kies dat van deze app. Niemand hoeft het over te typen.

## Goed om te weten

- De database om bij aan te melden heet `admin`. Veel programma's vragen daarnaar als `authSource=admin`.
- Deze gebruiker mag alles in de database. Geef die alleen aan apps die je vertrouwt.
- Er is geen automatische kopie van de map. Maak een kopie met `mongodump` en bewaar die ergens anders.

## Meer

- [Documentatie van MongoDB](https://www.mongodb.com/docs/manual/) (Engels)
