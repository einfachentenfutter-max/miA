"""Entpackt die zuletzt hochgeladene ZIP des Repos als fertige Website.

Aufruf im Repo-Ordner: python3 unpack_site.py ZIELORDNER
"""
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

PLACEHOLDER = """<!doctype html>
<html lang="de"><meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Bald verfügbar</title>
<body style="font-family:sans-serif;text-align:center;padding:20vh 1rem">
<h1>Hier entsteht eine Website</h1>
<p>Es wurde noch keine ZIP-Datei hochgeladen.</p>
</body></html>
"""


def git(*args):
    return subprocess.run(
        ["git", *args], check=True, capture_output=True, text=True
    ).stdout


def newest_zip():
    names = [n for n in git("ls-files", "-z").split("\0") if n.lower().endswith(".zip")]
    if not names:
        return None
    return max(names, key=lambda n: (int(git("log", "-1", "--format=%ct", "--", n)), n))


def fix_name(info):
    """macOS speichert UTF-8-Namen oft ohne die passende Kennzeichnung."""
    if not info.flag_bits & 0x800:
        try:
            info.filename = info.filename.encode("cp437").decode("utf-8")
        except UnicodeError:
            pass


def is_junk(name):
    parts = name.split("/")
    return "__MACOSX" in parts or ".git" in parts or parts[-1] in (".DS_Store", "Thumbs.db")


def unpack(archive, folder):
    try:
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                fix_name(info)
                if not is_junk(info.filename):
                    z.extract(info, folder)  # entfernt absolute Pfade und ".."
    except zipfile.BadZipFile:
        sys.exit(f"::error::{archive} ist keine gültige ZIP-Datei.")
    except RuntimeError as e:
        sys.exit(f"::error::{archive} lässt sich nicht entpacken (Passwortschutz?): {e}")


def find_root(folder, archive):
    pages = [p for p in folder.rglob("*") if p.is_file() and p.name.lower() == "index.html"]
    if not pages:
        sys.exit(f"::error::In {archive} wurde keine index.html gefunden.")
    page = min(pages, key=lambda p: (len(p.parts), str(p)))
    if page.name != "index.html":
        page = page.rename(page.with_name("index.html"))
    if (page.parent / "package.json").exists():
        print("::warning::Die ZIP enthält eine package.json. Falls die Seite leer bleibt, "
              "lade den fertigen Build-Ordner (meist dist oder build) als ZIP hoch.")
    return page.parent


def main():
    target = Path(sys.argv[1])
    archive = newest_zip()
    if archive is None:
        target.mkdir(parents=True)
        (target / "index.html").write_text(PLACEHOLDER, encoding="utf-8")
        print("Keine ZIP vorhanden, Platzhalterseite wird veröffentlicht.")
        return
    with tempfile.TemporaryDirectory() as tmp:
        unpack(archive, Path(tmp))
        shutil.copytree(find_root(Path(tmp), archive), target)
    print(f"Veröffentlicht wird: {archive}")


if __name__ == "__main__":
    main()
