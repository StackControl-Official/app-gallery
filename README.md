# StackControl app gallery

The well-known apps a tenant can put online without knowing an image name:

| For | Apps |
|---|---|
| Websites | nginx, Apache with PHP, WordPress |
| Programming | Gitea, JupyterLab |
| Sensors and devices | Mosquitto (MQTT), Node-RED, InfluxDB, Grafana |
| Databases and fast memory | PostgreSQL, MariaDB, MongoDB, Valkey |

This repository holds the list, the questions each app asks, and the bot that keeps the
versions up to date.

**Status: format 2, checked and signed.** StackControl reads it with a release that knows format 2; an older one keeps the last
list of format 1.

## The files of an app

| File | Says |
|---|---|
| `apps/<app>/compose.yaml` | What runs: images, variables, kept folders. One service is one app; several services arrive as a group |
| `apps/<app>/app.yaml` | What StackControl shows and asks: name, sizes, who can reach it, the setup questions, what to do afterwards |
| `apps/<app>/README.md` and `README.nl.md` | The page about the app, for people: when to choose it, how to use it, what to watch out for. GitHub shows it too |
| `apps/<app>/logo.svg` | The logo, if its maker lets us use it. Without one the portal shows the first letters |

`schema/app.schema.json` describes `app.yaml`. Editors with YAML support use it for completion and errors.

## The setup wizard

The portal draws the wizard from `setup` in `app.yaml`; no app has a screen of its own. Every answer fills the
`${NAME}` with the same name in `compose.yaml`, so one password can go to a site and to its database.

```yaml
setup:
  - id: DB_PASSWORD
    kind: secret          # secret, text or choice
    generate: 32          # made up for the tenant, who may type one instead
    later: first-start    # only read the first time: a later change would do nothing
    label: { en: Password, nl: Wachtwoord }
  - id: ADMIN_PASSWORD
    kind: secret
    generate: 24
    show: true            # somebody signs in with it, so they see it before the app is made
    later: restart
    label: { en: Password, nl: Wachtwoord }
after:
  - en: Put your files in the folder site.
    nl: Zet je bestanden in de map site.
    folder: site          # a button to this kept folder
  - en: Open the site and finish the installation right away.
    nl: Open de site en rond de installatie meteen af.
    open: web             # a button to the address of this service
```

Rules that keep it small:

- **Three kinds of question and at most eight per app.** No conditions and no scripts: a list that is fetched by
  itself must never be able to run anything on a cluster or in the console.
- **Nobody has to answer.** A secret is made up and the rest has a default. `level: details` hides a question from
  people who chose Plain words.
- **Secrets are never in this repository.** A variable with PASSWORD, SECRET, TOKEN or KEY in its name must come
  from a `secret` question; the check refuses anything else.
- **Nobody copies a password.** `share: true` lets another app in the same project use a secret: the tenant picks
  "password of shop-db", and no one sees it.
- **Nobody is locked out.** Nobody can read a secret back. `show: true` marks one that a person needs, to sign in or to fill
  in on a device. The wizard shows it, with a button to copy it. Leave it off for a password between two apps.
- **A login from the first second.** An app that can be reached from the internet and has no login of its own accord gets one
  in `compose.yaml`, with `entrypoint` or `command`. The password goes in through a variable, never into the text.
- **An app is found by what people call it.** `also` has the words for that, such as `redis` for Valkey. They are not shown.
- **`later` is honest.** Databases read their password only the first time. The portal must not offer a change that
  does nothing.
- **Every text in English and Dutch.**

## The page of an app

The portal shows `README.md`, or `README.nl.md` in Dutch, on the page where somebody decides to put the app online. What
`app.yaml` already says (version, sizes, ports, licence) is drawn beside it, so leave it out of the text: it would go
out of date.

Use titles with `##`, paragraphs, lists, bold, italic, code and links to `https://`. The check refuses HTML, pictures and
tables: a picture from elsewhere tells its server who looked, and HTML in a list that updates itself could run something
in the portal. The portal must hold to the same rules, not trust this check. Both languages have the same titles, lists
and links.

## Logos

A logo is a square `logo.svg` with shapes and colours only. The check refuses scripts, links, styles and text, and the
portal shows it as a picture, never as part of its own page.

**Being able to download a logo does not mean we may show it.** The owner of StackControl decided on 21 December 2026 to show
them while StackControl is only used internally. **Before anybody outside can use it, each logo below without a "yes" needs
its maker's permission, or has to go.** As read on 19 December 2026:

| App | May stay | What the maker says |
|---|---|---|
| WordPress | Yes | Services may use the name and logo to [refer to and explain what they offer](https://wordpressfoundation.org/trademark-policy) |
| PostgreSQL | No, ask first | Using the name for facts is fine; other uses, such as the elephant, [need approval](https://www.postgresql.org/about/policies/trademarks/) |
| MariaDB | No, ask first | Only [its own versions of the logo](https://mariadb.com/about-us/logos/), unchanged, and ask for clearance outside Finland |
| MongoDB | No, ask first | [Not for a database service from somebody else](https://www.mongodb.com/legal/trademark-usage-guidelines) |
| nginx, Apache with PHP, Gitea, JupyterLab, Mosquitto, Node-RED, InfluxDB, Grafana | Rules not read yet | |
| Valkey | No, ask first | The name is fine in true statements; the logo in a commercial product [needs written permission](https://www.linuxfoundation.org/legal/trademark-usage) |

The names and logos belong to their makers. StackControl is not part of them and they do not endorse it. The files
come from [Simple Icons](https://simpleicons.org), Valkey's from its own site.

## Versions

Images are pinned by tag and digest. Dependabot looks every day and opens a pull request for a newer version. The
check starts the app with it, twice: new, and again with the folders it kept. If it answers both times, the pull
request is merged by itself.

A new main version (PostgreSQL 18 to 19) is never taken by itself: the data of a running database does not fit it.
Somebody adds it by hand.

**A new version here never changes an app that runs.** The tenant is told, and chooses the moment.

## What a pull request runs

| Changed | Checked | Started |
|---|---|---|
| Only `README.md`, `LICENSE` or `docs/` here | Nothing | Nothing |
| A page or logo of an app | Every app | Nothing |
| `app.yaml` or `compose.yaml` of an app | Every app | That app |
| `tools/` | Every app | Every app |

## Signing

When an app changes on `main`, the whole list becomes one file with one signature:

```
https://github.com/StackControl-Official/app-gallery/releases/latest/download/gallery.json
https://github.com/StackControl-Official/app-gallery/releases/latest/download/gallery.json.sig
```

The signature is Ed25519 over the exact bytes of `gallery.json`, in base64. The public key is `keys/gallery.pub`. To check it:

```sh
base64 -d gallery.json.sig > signature
openssl pkeyutl -verify -rawin -pubin -inkey keys/gallery.pub -in gallery.json -sigfile signature
```

What a cluster must do:

- **Check the signature before reading the file**, with the key that came with StackControl. Never fetch the key from here:
  whoever can change the list could change that too.
- **Check `type` and `format`**, and refuse a `serial` lower than the one it has. An old list has a correct signature as well.
- **Keep the last good list** when fetching or checking fails, and say how old it is.
- **Check the content again**: the schema, the page rules and the logo rules. A signature says who made it, not that it is safe.

The key exists only as a GitHub secret and nobody has a copy. It signs this list and nothing else, never a StackControl
release. If it is lost or stolen: make a new one, put its public key here and in the next StackControl release, and remove
the old one there. Until a cluster has that release it keeps its last good list, or, if the key was stolen, should be told
to stop fetching. So never rewrite the history of `main`: `serial` counts its commits.

## Adding or changing an app

Only Docker is needed:

```sh
docker build -q -t app-gallery-check -f tools/Dockerfile .
docker run --rm app-gallery-check check
docker run --rm -v /var/run/docker.sock:/var/run/docker.sock app-gallery-check start wordpress
```

`start` makes containers, a network and volumes named `gallery-test-…` and removes them afterwards.

## Setting up this repository

| Step | Where | Done |
|---|---|---|
| Checks run on GitHub's own runners, never on ours: this repository is public | `.github/workflows/check.yml` | Yes |
| Dependabot version updates | `.github/dependabot.yml` | On by itself once the file is on `main` |
| Workflow may merge the bot's pull requests | `permissions` in `.github/workflows/check.yml` | Yes |
| The key that signs the list | Environment `signing`, secret `GALLERY_SIGNING_KEY`; only `main` can use it | Yes |
| `main` changes only through a pull request that passed `check`; nobody can rewrite or delete it | Settings, Rules, "main only through checked pull requests" | Yes |

That is the only secret. See [Signing](#signing).

## What is still needed

1. **StackControl checks the signature** with the public key it is built with, and the rules under [Signing](#signing).
2. **Clusters fetch it** and keep the last good copy; a cluster without internet gets the list with its StackControl release.
3. **The operator picks** which apps to offer, on Configure › Apps of a cluster. An app with a `notice`, such as
   MongoDB, starts switched off until the operator has read and accepted it.
4. **The gallery in the tenant portal**: browse the apps, the page of one app, and from there the wizard that puts it
   online, all from `app.yaml`.
5. **One app using the secret of another** in its project, for secrets marked `share`.
6. **A copy of the images.** Docker Hub limits downloads without a login per internet address, and all nodes of a
   cluster share one or a few. Let a cluster keep its own copy of what the gallery offers, checked by digest.

## Licences

The list only names images; a tenant's app fetches them from their makers. Some licences limit who may offer the
software as a service. **Read these before offering them to tenants, and ask for legal advice:**

- **MongoDB: SSPL-1.0.** Whoever offers MongoDB itself to others as a service must publish the source code of the whole service.

Redis is left out on purpose. Its [trademark rules](https://redis.io/legal/trademark-policy/) ask for an agreement before a
hosted service that gives customers Redis itself may use the name, and its licences limit such a service too. Valkey
continues the last version with a free licence (BSD) and works with most programs that ask for Redis.

The files in this repository have the Apache License 2.0 (`LICENSE`). The apps they name keep their own licences.

## Good to know per app

- **MongoDB** does not start on a processor without AVX. `needs: [avx]` hides it there. The small virtual machine
  an app runs in must pass AVX on too.
- **InfluxDB** stays on version 2: version 3 has no web page to sign in to.
- **JupyterLab** uses the small image. The scientific ones are larger than an app's disk. Packages go into the kept folder.
- **Gitea** makes the first account itself, before the site opens, so nobody else can take it.
- **Apache with PHP** uses the image of serversideup: PHP's own has no drivers for MariaDB and PostgreSQL.
- **Left out on purpose:** n8n (its licence limits hosting it for others), Adminer and phpMyAdmin (a public way to every
  database of a project), and code-server (it needs HTTPS).
- **WordPress** has no password until somebody finishes its installation in the browser.
- **Valkey** keeps nothing: it is set up as a cache, with 200 MB of the 256 MB for data.
