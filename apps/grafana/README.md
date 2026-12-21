# Grafana

Draws graphs and meters from your data and puts them together on a dashboard. Choose it to show what your sensors
measured, or how your own program is doing.

## Right after it is online

Open the address and sign in. Under *Connections*, *Data sources*, add where your data is. For InfluxDB from this gallery,
choose *Flux* as the language and fill in:

```text
URL           http://influxdb.internal:8086
Organization  school
Bucket        measurements
```

The token is the one you chose for InfluxDB. PostgreSQL and MariaDB work too, with their own address and password.

## Good to know

- Change your password in Grafana itself, under your profile. The one you choose here only counts at the first start.
- Add the others of your team in Grafana. Nobody can make an account without you.
- There is no automatic copy of its folder. Save a dashboard you cannot lose with *Export*.
- As long as the address starts with `http://`, others on the same network can read along. Do not use a password you
  use anywhere else.

## More

- [Documentation of Grafana](https://grafana.com/docs/grafana/latest/)
