# MariaDB

Stores the data of websites and programs made for MySQL or MariaDB, such as many web shops and older sites.

Starting with WordPress? Choose WordPress instead: it brings its own database.

## Use it from another app

Fill in these settings in the app that needs it:

```text
Address   orders-db.internal
Port      3306
Database  app
User      app
```

For the password, add a secret there and choose the one of this app. Nobody has to copy it.

## Good to know

- Keep it closed to the internet. Only your own apps and servers need it.
- A program that asks for MySQL usually works with it too. Check what its maker says.
- There is no automatic copy of its folder. Make a copy with `mariadb-dump` and keep it somewhere else.

## More

- [Documentation of MariaDB](https://mariadb.com/docs/)
