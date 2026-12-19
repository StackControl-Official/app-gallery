# Valkey

Makes a website or program faster by remembering answers for a while. Choose it when a program asks for Redis: most
of them work with Valkey too.

Use it only for what can be made again. It keeps nothing: after a restart it starts empty.

## Use it from another app

Fill in these settings in the app that needs it:

```text
Address  shop-cache.internal
Port     6379
```

For the password, add a secret there and choose the one of this app. Nobody has to copy it.

## Good to know

- It has no user name. If a program insists on one, use `default`.
- When the memory is full, it throws away what was used longest ago. You can also let it refuse new data.

## More

- [Documentation of Valkey](https://valkey.io/topics/)
