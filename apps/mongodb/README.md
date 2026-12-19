# MongoDB

Stores documents that do not all have the same fields. Choose it when a program asks for MongoDB.

## Use it from another app

Fill in these settings in the app that needs it:

```text
Address       orders-db.internal
Port          27017
User          app
Sign in with  admin
```

For the password, add a secret there and choose the one of this app. Nobody has to copy it.

## Good to know

- The sign-in database is called `admin`. Many programs want to know that as `authSource=admin`.
- The user may do everything in this database. Give it only to apps you trust.
- There is no automatic copy of its folder. Make a copy with `mongodump` and keep it somewhere else.

## More

- [Documentation of MongoDB](https://www.mongodb.com/docs/manual/)
