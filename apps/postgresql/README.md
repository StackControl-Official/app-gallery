# PostgreSQL

Stores the data of your own programs: customers, orders, articles. Choose it when a program asks for PostgreSQL, or when
you start something new and have no preference.

## Use it from another app

Fill in these settings in the app that needs it:

```text
Address   orders-db.internal
Port      5432
Database  app
User      app
```

For the password, add a secret there and choose the one of this app. Nobody has to copy it.

## Good to know

- Keep it closed to the internet. Only your own apps and servers need it.
- A new main version cannot read the folder of the one before. Make a copy first and load it into a new app.
- There is no automatic copy of its folder. Make a copy with `pg_dump` and keep it somewhere else.

## More

- [Documentation of PostgreSQL](https://www.postgresql.org/docs/)
