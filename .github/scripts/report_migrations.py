import json
import re
from pathlib import Path
from urllib.request import Request, urlopen


VERSION = r"([0-9]+\.[0-9]+\.[0-9]+)"
BUNDLE_URL = rf"https://cdn\.jsdelivr\.net/npm/bootstrap@{VERSION}/dist/js/bootstrap\.bundle\.min\.js"
SITE = Path(__file__).resolve().parents[2] / "site"


def version_tuple(version):
    return tuple(map(int, version.split(".")))


def versions_in_site(site):
    pages = sorted(site.glob("*.html"))
    if not pages:
        raise ValueError(f"Aucune page HTML dans {site}")

    bootstrap_css = (site / "bootstrap/css/bootstrap.css").read_text(encoding="utf-8")
    css_version = re.search(rf"Bootstrap\s+v{VERSION}\b", bootstrap_css)
    if css_version is None:
        raise ValueError("Version du CSS Bootstrap introuvable")

    installed = {"bootstrap.css": css_version[1]}
    for page in pages:
        matches = re.findall(BUNDLE_URL, page.read_text(encoding="utf-8"))
        if len(matches) != 1:
            raise ValueError(f"{page.name} : référence CDN du bundle Bootstrap manquante ou multiple")
        installed[page.name] = matches[0]
    return installed


def stable_versions():
    request = Request(
        "https://registry.npmjs.org/bootstrap",
        headers={"Accept": "application/vnd.npm.install-v1+json"},
    )
    with urlopen(request, timeout=20) as response:
        versions = json.load(response)["versions"]
    stable = sorted(version_tuple(version) for version in versions if re.fullmatch(VERSION, version))
    if not stable:
        raise ValueError("Aucune version stable publiée pour Bootstrap")
    return stable


def format_version(version):
    return ".".join(map(str, version))


def report(references, stable):
    versions = {version_tuple(version) for version in references.values()}
    latest = stable[-1]
    if len(versions) == 1:
        current = next(iter(versions))
        if latest <= current:
            return
        same_major = max((version for version in stable if version[0] == current[0]), default=current)
        same_major_update = format_version(same_major) if same_major > current else "—"
        installed_text = format_version(current)
    else:
        installed_text = "<br>".join(f"`{path}` : {version}" for path, version in references.items())
        same_major_update = "Versions à harmoniser"

    print("\n".join([
        "<!-- medisight-migration-bot -->",
        "## Version de Bootstrap",
        "",
        "| Dépendance | Utilisée | Mise à jour dans la même majeure | Dernière stable |",
        "| --- | --- | --- | --- |",
        f"| [Bootstrap](https://www.npmjs.com/package/bootstrap) | {installed_text} | {same_major_update} | {format_version(latest)} |",
        "",
        "Mettre à jour ensemble le CSS local, l’URL du bundle Bootstrap et son attribut `integrity`. Tester le menu mobile sur les quatre pages.",
        "",
        "Le workflow **Migrations Medisight** vérifie aussi le formulaire sur PHP 8.4, 8.5 et 8.6. Vérifier la version installée et la configuration de l’envoi de mails chez l’hébergeur avant une migration PHP.",
    ]))


if __name__ == "__main__":
    report(versions_in_site(SITE), stable_versions())
