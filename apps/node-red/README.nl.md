# Node-RED

Maak een programma door het te tekenen: een blok dat luistert, een blok dat beslist, een blok dat iets doet. Kies deze
voor projecten met sensoren, berichten en webdiensten, ook als je nog nooit hebt geprogrammeerd.

## Zodra die online staat

Open het adres en meld je aan. Heb je Mosquitto in hetzelfde project, sleep dan *mqtt in* op de pagina en vul in:

```text
Server  mosquitto.internal
Port    1883
```

De gebruikersnaam en het wachtwoord van Mosquitto vul je in bij *Security*.

## Goed om te weten

- Meer blokken voeg je toe met *Manage palette* in het menu. Die blijven, ook na een nieuwe versie.
- Wat je in een flow maakt, zoals een webpagina met *http in*, heeft geen wachtwoord, tenzij je er daar een toevoegt.
- Druk op *Deploy* om op te slaan. Er is geen automatische kopie: maak er af en toe een met *Export* in het menu.
- Zolang het adres met `http://` begint, kunnen anderen op hetzelfde netwerk meelezen. Gebruik geen wachtwoord dat je
  ook ergens anders gebruikt.

## Meer

- [Documentatie van Node-RED](https://nodered.org/docs/) (Engels)
- [Maak je eerste flow](https://nodered.org/docs/tutorials/first-flow) (Engels)
