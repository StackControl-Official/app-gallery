# Mosquitto

Geeft MQTT-berichten door: een sensor stuurt de temperatuur, en elk programma dat die wil weten krijgt hem. Kies deze
voor projecten met een ESP32, een Arduino of een Raspberry Pi.

Past goed bij Node-RED, dat zonder veel programmeren iets met de berichten doet.

## Gebruiken

Vul deze instellingen in bij je apparaat of app:

```text
Adres      mosquitto.internal
Poort      1883
Gebruiker  mqtt
```

Het wachtwoord is het wachtwoord dat je koos. Een eerste test vanaf een computer die erbij kan:

```text
mosquitto_sub -h ADRES -u mqtt -P WACHTWOORD -t test
mosquitto_pub -h ADRES -u mqtt -P WACHTWOORD -t test -m hallo
```

## Goed om te weten

- Een apparaat buiten je project heeft het openbare adres nodig. Kies daarvoor *Iedereen op internet*.
- De berichten zijn niet versleuteld. Stuur van buiten je project niets wat geheim is.
- Iedereen gebruikt dezelfde gebruikersnaam en hetzelfde wachtwoord. Een nieuw wachtwoord werkt na een herstart, meteen
  voor elk apparaat.
- Mosquitto bewaart berichten met het kenmerk *retained*, geen geschiedenis. Gebruik InfluxDB om terug te kijken.

## Meer

- [Documentatie van Mosquitto](https://mosquitto.org/documentation/) (Engels)
- [Wat MQTT is](https://mqtt.org/getting-started/) (Engels)
