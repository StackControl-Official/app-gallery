# Apache with PHP

Draait je eigen PHP-site, zoals XAMPP dat op je computer doet. Kies deze voor een cursus webontwikkeling of een site met een
formulier, een login of een database. Gewone HTML, CSS en JavaScript werken ook.

Wil je schrijven zonder te programmeren? Kies WordPress.

## Je site erop zetten

Open de map *site* en upload je bestanden. De pagina die mensen het eerst zien heet `index.php` of `index.html`. Wijzigingen
zijn er meteen, zonder herstart.

## Met een database

Zet MariaDB online in hetzelfde project en maak vanuit PHP zo verbinding:

```text
$db = new PDO('mysql:host=mariadb.internal;dbname=app', 'app', getenv('DB_PASSWORD'));
```

Voeg `DB_PASSWORD` toe bij *Instellingen* van deze app, als geheim, en kies het wachtwoord van MariaDB. PostgreSQL werkt
net zo, met `pgsql:`.

## Goed om te weten

- Schrijf nooit een wachtwoord in een bestand van je site. Gebruik een instelling, zoals hierboven.
- Laat fouten alleen op de pagina zien zolang je bouwt: ze vertellen vreemden hoe je site werkt.
- Een bestand `.htaccess` werkt, bijvoorbeeld om alle pagina's naar `index.php` te sturen.

## Meer

- [Leer PHP](https://www.php.net/manual/en/tutorial.php) (Engels)
- [Over deze image](https://serversideup.net/open-source/docker-php/docs) (Engels)
