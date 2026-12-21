"""Check the gallery, or start its apps to see that they work.

  python tools/gallery.py check            every app against the schema and the rules
  python tools/gallery.py start [app ...]  start each app with made-up answers, twice
  python tools/gallery.py bundle <serial> <commit> <made>  print the whole list as one file
"""

import json
import os
import re
import secrets
import string
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ElementTree
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent.parent
APPS = ROOT / "apps"
BUSYBOX = "public.ecr.aws/docker/library/busybox:1.37@sha256:5b0da975d434fb4475a57a353c505122dffbe8b066b7414a3a4391e20bc41028"

# A gallery app uses the small part of Compose that StackControl can run as it is.
SERVICE_KEYS = {"image", "entrypoint", "command", "environment", "volumes", "depends_on"}
PINNED = re.compile(r"^[a-z0-9./_-]+:[\w.-]+@sha256:[0-9a-f]{64}$")
VARIABLE = re.compile(r"(?<!\$)\$\{([^}]*)\}")
SECRET_NAME = re.compile(r"PASSWORD|SECRET|TOKEN|KEY", re.I)


def load(name):
    folder = APPS / name
    return (yaml.safe_load((folder / "app.yaml").read_text()),
            yaml.safe_load((folder / "compose.yaml").read_text()),
            (folder / "compose.yaml").read_text())


def problems(name, validator):
    app, compose, text = load(name)
    out = [f"app.yaml {'/'.join(map(str, e.path))}: {e.message}" for e in validator.iter_errors(app)]
    if out:
        return out
    services, volumes = compose.get("services", {}), set(compose.get("volumes") or {})
    if set(compose) - {"name", "services", "volumes"}:
        out.append(f"compose.yaml: not supported: {sorted(set(compose) - {'name', 'services', 'volumes'})}")
    if set(services) != set(app["services"]):
        out.append("the services in app.yaml and compose.yaml differ")
        return out

    used = set(VARIABLE.findall(text))
    asked = {field["id"] for field in app["setup"]}
    out += [f"${{{v}}} is used but not asked in setup" for v in sorted(used - asked)]
    out += [f"setup asks {v} but nothing uses it" for v in sorted(asked - used)]
    secret_ids = {f["id"] for f in app["setup"] if f["kind"] == "secret"}

    mounted = set()
    for key, service in services.items():
        extra = set(service) - SERVICE_KEYS
        if extra:
            out.append(f"{key}: not supported: {sorted(extra)}")
        for part in ("entrypoint", "command"):
            words = service.get(part, [])
            if not isinstance(words, list) or not all(isinstance(word, str) for word in words):
                out.append(f"{key}: write {part} as a list of texts")
        if not PINNED.match(service.get("image", "")):
            out.append(f"{key}: the image needs a tag and a digest")
        for env, value in (service.get("environment") or {}).items():
            if SECRET_NAME.search(env) and "RANDOM" not in env:
                found = VARIABLE.fullmatch(str(value))
                if not found or found.group(1) not in secret_ids:
                    out.append(f"{key}: {env} must come from a secret in setup")
        own = set()
        for mount in service.get("volumes") or []:
            source = str(mount).split(":")[0]
            if source not in volumes:
                out.append(f"{key}: {mount} is not a named volume")
            own.add(source)
        if own & mounted:
            out.append(f"{key}: {sorted(own & mounted)} is used by two services; one app writes in a kept folder")
        mounted |= own
        if own != set(app["services"][key]["keep"]):
            out.append(f"{key}: keep in app.yaml and volumes in compose.yaml differ")
    if volumes - mounted:
        out.append(f"volumes nobody uses: {sorted(volumes - mounted)}")

    for field in app["setup"]:
        if field["kind"] == "text" and "default" in field and not re.search(field["pattern"], field["default"]):
            out.append(f"{field['id']}: the default does not match its own pattern")
        if field["kind"] == "choice" and field["default"] not in [o["value"] for o in field["options"]]:
            out.append(f"{field['id']}: the default is not one of the options")
        if field.get("level") == "details" and field["kind"] == "text" and "default" not in field:
            out.append(f"{field['id']}: hidden under Details, so it needs a default")
    for step in app["after"]:
        if "open" in step and step["open"] not in services:
            out.append(f"after: there is no service {step['open']}")
        if "folder" in step and step["folder"] not in volumes:
            out.append(f"after: there is no folder {step['folder']}")
    return out + page_problems(name, app) + logo_problems(name)


def page_problems(name, app):
    """The app's page in both languages. The portal draws it from this small part of Markdown and nothing else."""
    out, shapes = [], []
    for file in ("README.md", "README.nl.md"):
        path = APPS / name / file
        if not path.exists():
            out.append(f"{file} is missing")
            continue
        text = path.read_text()
        bare = re.sub(r"```.*?```|`[^`\n]*`", "", text, flags=re.S)
        links = re.findall(r"\]\(([^)]*)\)", bare)
        rules = {
            "start with the name of the app as title": not text.startswith(f"# {app['name']}\n"),
            "at most 4000 characters": len(text) > 4000,
            "only titles with ##": bool(re.search(r"^#{3,}|^#(?!#)", bare.split("\n", 1)[1], re.M)),
            "no HTML": bool(re.search(r"<[A-Za-z/!]", bare)),
            "no pictures": "![" in bare,
            "no tables": bool(re.search(r"^\s*\|", bare, re.M)),
            "no link definitions": bool(re.search(r"^\s*\[[^\]]+\]:", bare, re.M)),
            "links are https://": any(not re.fullmatch(r"https://[\w./-]+", link) for link in links),
        }
        out += [f"{file}: {rule}" for rule, broken in rules.items() if broken]
        shapes.append((len(re.findall(r"^## ", bare, re.M)), text.count("```"), len(re.findall(r"^- ", bare, re.M)), links))
    if len(shapes) == 2 and shapes[0] != shapes[1]:
        out.append("README.md and README.nl.md differ in titles, lists, examples or links")
    return out


# An SVG can hold scripts, links and styles that fetch things. A logo needs only shapes and colours.
SHAPES = {"svg", "title", "g", "path", "circle", "ellipse", "rect", "polygon", "defs", "linearGradient", "radialGradient", "stop"}
LOOKS = {"role", "viewBox", "width", "height", "id", "d", "cx", "cy", "r", "rx", "ry", "x", "y", "x1", "y1", "x2", "y2", "points",
         "fill", "fill-rule", "clip-rule", "fill-opacity", "opacity", "stroke", "stroke-width", "stroke-linecap",
         "stroke-linejoin", "transform", "offset", "stop-color", "stop-opacity", "gradientUnits", "gradientTransform"}


def logo_problems(name):
    path = APPS / name / "logo.svg"
    if not path.exists():
        return []  # The portal shows the first letters of the app instead.
    text = path.read_text()
    if len(text) > 20_000:
        return ["logo.svg: at most 20 kB"]
    if "<!" in text or "<?" in text:
        return ["logo.svg: no comments, document types or entities"]
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError as error:
        return [f"logo.svg: {error}"]
    out = []
    box = (root.get("viewBox") or "").split()
    if len(box) != 4 or box[2] != box[3]:
        out.append("logo.svg: the viewBox must be square")
    for element in root.iter():
        space, _, tag = element.tag.rpartition("}")
        if space != "{http://www.w3.org/2000/svg" or tag not in SHAPES:
            out.append(f"logo.svg: <{tag}> is not allowed")
        for key, value in element.attrib.items():
            if key not in LOOKS or ("url(" in value.lower() and not re.fullmatch(r"url\(#[\w-]+\)", value)):
                out.append(f"logo.svg: {key} is not allowed on <{tag}>")
    return out


def check():
    validator = Draft202012Validator(json.loads((ROOT / "schema" / "app.schema.json").read_text()))
    bad = 0
    for name in names():
        found = problems(name, validator)
        bad += len(found)
        print(f"{name}: {'good' if not found else ''}")
        for line in found:
            print(f"  {line}")
    return bad


def bundle(serial, commit, made):
    """Everything a cluster needs in one file, so there is one signature to check."""
    apps = []
    for name in names():
        app, compose, _ = load(name)
        folder = APPS / name
        logo = folder / "logo.svg"
        apps.append({
            "id": name,
            "app": app,
            "compose": compose,
            "page": {"en": (folder / "README.md").read_text(), "nl": (folder / "README.nl.md").read_text()},
            "logo": logo.read_text() if logo.exists() else None,
        })
    return {"type": "stackcontrol-app-gallery", "format": 2, "serial": int(serial), "commit": commit, "made": made, "apps": apps}


def names():
    return sorted(p.name for p in APPS.iterdir() if p.is_dir())


def answer(field):
    if field["kind"] == "secret":
        letters = string.ascii_letters + string.digits
        return "".join(secrets.choice(letters) for _ in range(field["generate"]))
    return field.get("default") or "example"


def start(name):
    app, _, _ = load(name)
    project = f"gallery-test-{name}"
    env = {**os.environ, **{f["id"]: answer(f) for f in app["setup"]}}
    # As on a cluster: an app that ends by itself is started again.
    again = Path(tempfile.mkdtemp()) / "again.yaml"
    again.write_text(json.dumps({"services": {service: {"restart": "on-failure"} for service in app["services"]}}))
    compose = ["docker", "compose", "-p", project, "-f", str(APPS / name / "compose.yaml"), "-f", str(again)]

    def run(*args, quiet=False):
        return subprocess.run([*compose, *args], env=env, check=False,
                              stdout=subprocess.DEVNULL if quiet else None, stderr=subprocess.STDOUT if quiet else None)

    def answers(service, probe):
        if "tcp" in probe:
            command = ["nc", "-z", "-w", "2", service, str(probe["tcp"])]
        else:
            command = ["wget", "-q", "-T", "5", "-O", "/dev/null", f"http://{service}:{probe['http']}{probe['path']}"]
        return subprocess.run(["docker", "run", "--rm", "--network", f"{project}_default", BUSYBOX, *command],
                              capture_output=True, check=False).returncode == 0

    def settled():
        """Every service answers, and still does ten seconds later: databases restart once while they set up."""
        for _ in range(120):
            if all(answers(s, c["check"]) for s, c in app["services"].items()):
                time.sleep(10)
                if all(answers(s, c["check"]) for s, c in app["services"].items()):
                    return True
            time.sleep(2)
        return False

    try:
        # The second start uses the folders of the first, as an app does at every new version.
        for turn in ("first start", "start with kept folders"):
            if run("up", "-d", "--quiet-pull").returncode or not settled():
                print(f"{name}: {turn} FAILED")
                run("logs", "--tail", "40")
                return False
            print(f"{name}: {turn} good", flush=True)
            run("down", quiet=True)
        return True
    finally:
        run("down", "-v", quiet=True)


if __name__ == "__main__":
    if sys.argv[1:2] == ["check"]:
        sys.exit(1 if check() else 0)
    if sys.argv[1:2] == ["start"]:
        results = [start(name) for name in (sys.argv[2:] or names())]
        sys.exit(0 if all(results) else 1)
    if sys.argv[1:2] == ["bundle"] and len(sys.argv) == 5:
        print(json.dumps(bundle(*sys.argv[2:]), ensure_ascii=False, sort_keys=True, separators=(",", ":")))
        sys.exit(0)
    sys.exit(__doc__)
