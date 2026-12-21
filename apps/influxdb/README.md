# InfluxDB

Keeps measurements with the time they were made: temperature, power use, how busy it is. Choose it when you want to
look back at what sensors or programs measured.

It goes well with Node-RED, which fills it, and Grafana, which draws it.

## Use it from another app

Fill in these settings in the app that needs it:

```text
Address       http://influxdb.internal:8086
Organization  school
Bucket        measurements
```

The token is the one you chose. In Node-RED, add *node-red-contrib-influxdb* with *Manage palette* and choose version 2.0.

## Good to know

- It has a web page of its own. You can only open it from outside when everyone on the internet can reach it.
- The token may do everything. Make one with fewer rights on its web page for a program you share with others.
- It keeps everything until its folder is full. Set how long a bucket keeps its data on its web page.
- There is no automatic copy of its folder. Make a copy with `influx backup` and keep it somewhere else.

## More

- [Documentation of InfluxDB](https://docs.influxdata.com/influxdb/v2/)
