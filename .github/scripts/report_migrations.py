import json
import re
from pathlib import Path
from urllib.request import Request, urlopen


VERSION = r"([0-9]+\.[0-9]+\.[0-9]+)"
CDN_REFERENCES = {
    "bootstrap": rf"/bootstrap/{VERSION}/js/[^\s\"']+\.js",
    "jquery": rf"/jquery-{VERSION}(?:\.slim)?(?:\.min)?\.js",
    "popper.js": rf"/popper\.js/{VERSION}/[^\s\"']+\.js",
}
SITE = Path(__file__).resolve().parents[2] / "site"


def version_tuple(version):
    return tuple(map(int, version.split(".")))


def versions_in_site(site):
    pages = sorted(site.glob("*.html"))
    if not pages:
        raise ValueError(f"Aucune page HTML dans {site}")

    bootstrap_css = (site / "bootstrap/css/bootstrap.css").read_text(encoding="utf-8")
    css_version = re.search(rf"Bootstrap v{VERSION}\b", bootstrap_css)
    if css_version is None:
        raise ValueError("Version du CSS Bootstrap introuvable")

    installed = {package: {} for package in CDN_REFERENCES}
    installed["bootstrap"]["bootstrap.css"] = css_version[1]
    for page in pages:
        html = page.read_text(encoding="utf-8")
        for package, pattern in CDN_REFERENCES.items():
            matches = re.findall(pattern, html)
            if len(matches) != 1:
                raise ValueError(f"{page.name} : référence CDN de {package} manquante ou multiple")
            installed[package][page.name] = matches[0]
    return installed


def stable_versions(package):
    request = Request(
        f"https://registry.npmjs.org/{package}",
        headers={"Accept": "application/vnd.npm.install-v1+json"},
    )
    with urlopen(request, timeout=20) as response:
        versions = json.load(response)["versions"]
    stable = sorted(version_tuple(version) for version in versions if re.fullmatch(VERSION, version))
    if not stable:
        raise ValueError(f"Aucune version stable publiée pour {package}")
    return stable


def format_version(version):
    return ".".join(map(str, version))


def report(installed):
    rows = []
    for package, references in installed.items():
        versions = {version_tuple(version) for version in references.values()}
        stable = stable_versions(package)
        latest = stable[-1]
        if len(versions) == 1:
            current = next(iter(versions))
            if latest <= current:
                continue
            same_major = max((version for version in stable if version[0] == current[0]), default=current)
            same_major_update = format_version(same_major) if same_major > current else "—"
            installed_text = format_version(current)
        else:
            installed_text = "<br>".join(f"`{path}` : {version}" for path, version in references.items())
            same_major_update = "Versions à harmoniser"
        rows.append(f"| [{package}](https://www.npmjs.com/package/{package}) | {installed_text} | {same_major_update} | {format_version(latest)} |")

    if rows:
        print("\n".join([
            "<!-- medisight-migration-bot -->",
            "## Versions des dépendances du site",
            "",
            "| Dépendance | Utilisée | Mise à jour dans la même majeure | Dernière stable |",
            "| --- | --- | --- | --- |",
            *rows,
            "",
            "Mettre à jour ensemble le CSS local et le script Bootstrap des pages. Tester le menu mobile sur les quatre pages.",
            "Pour Bootstrap 5, adapter les attributs `data-toggle` et `data-target` en `data-bs-*` et vérifier la suppression de jQuery ainsi que la transition vers Popper 2 (`@popperjs/core`).",
            "",
            "Le workflow **Migrations Medisight** vérifie aussi le formulaire sur PHP 8.4, 8.5 et 8.6. Vérifier la version installée et la configuration de l’envoi de mails chez l’hébergeur avant une migration PHP.",
        ]))


if __name__ == "__main__":
    report(versions_in_site(SITE))
