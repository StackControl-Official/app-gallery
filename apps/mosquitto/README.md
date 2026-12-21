# Mosquitto

Passes MQTT messages on: a sensor sends its temperature, and every program that wants to know gets it. Choose it for
projects with an ESP32, an Arduino or a Raspberry Pi.

It goes well with Node-RED, which does something with the messages without much programming.

## Use it

Fill in these settings in your device or app:

```text
Address   mosquitto.internal
Port      1883
User      mqtt
```

The password is the one you chose. A first test from a computer that can reach it:

```text
mosquitto_sub -h ADDRESS -u mqtt -P PASSWORD -t test
mosquitto_pub -h ADDRESS -u mqtt -P PASSWORD -t test -m hello
```

## Good to know

- A device outside your project needs the public address. Choose *Everyone on the internet* for that.
- The messages are not encrypted. Do not send anything secret from outside your project.
- Everybody uses the same user name and password. A new password works after a restart, on every device at once.
- It keeps messages marked *retained*, not a history. Use InfluxDB to look back.

## More

- [Documentation of Mosquitto](https://mosquitto.org/documentation/)
- [What MQTT is](https://mqtt.org/getting-started/)
