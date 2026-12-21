# Apache with PHP

Runs your own PHP site, the way XAMPP does on your computer. Choose it for a course in web development or a site with a
form, a login or a database. Plain HTML, CSS and JavaScript work too.

Want to write without programming? Choose WordPress.

## Put your site on it

Open the folder *site* and upload your files. The page people see first is called `index.php` or `index.html`. Changes are
there at once, without a restart.

## With a database

Put MariaDB online in the same project and connect from PHP like this:

```text
$db = new PDO('mysql:host=mariadb.internal;dbname=app', 'app', getenv('DB_PASSWORD'));
```

Add `DB_PASSWORD` under *Settings* of this app, as a secret, and choose the password of MariaDB. PostgreSQL works the same way
with `pgsql:`.

## Good to know

- Never write a password in a file of your site. Use a setting, as above.
- Let it show mistakes on the page only while you are building: they tell strangers how your site works.
- A file `.htaccess` works, for example to send all pages to `index.php`.

## More

- [Learn PHP](https://www.php.net/manual/en/tutorial.php)
- [About this image](https://serversideup.net/open-source/docker-php/docs)
