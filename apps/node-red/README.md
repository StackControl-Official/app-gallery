# Node-RED

Build a program by drawing it: a block that listens, a block that decides, a block that does something. Choose it for
projects with sensors, messages and web services, also when you have never programmed.

## Right after it is online

Open the address and sign in. With Mosquitto in the same project, drag *mqtt in* onto the page and fill in:

```text
Server  mosquitto.internal
Port    1883
```

The user name and password of Mosquitto go under *Security*.

## Good to know

- Add more blocks with *Manage palette* in the menu. They stay, also after a new version.
- What you make in a flow, such as a web page with *http in*, has no password unless you add one there.
- Press *Deploy* to save. There is no automatic copy: make one now and then with *Export* in the menu.
- As long as the address starts with `http://`, others on the same network can read along. Do not use a password you
  use anywhere else.

## More

- [Documentation of Node-RED](https://nodered.org/docs/)
- [Make your first flow](https://nodered.org/docs/tutorials/first-flow)
