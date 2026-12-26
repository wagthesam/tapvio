#!/usr/bin/env python3
"""Build the landing page from page.yml into dist/."""
import datetime as dt
import shutil
import subprocess
from pathlib import Path
from urllib.parse import urlparse

import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"


def last_updated() -> str:
    """Date of the last commit that changed page.yml."""
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", "page.yml"],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or dt.date.today().isoformat()


def main() -> None:
    page = yaml.safe_load((ROOT / "page.yml").read_text(encoding="utf-8"))
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=True,
                      undefined=StrictUndefined, trim_blocks=True, lstrip_blocks=True)
    env.filters["domain"] = lambda url: urlparse(url).netloc.removeprefix("www.")

    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(ROOT / "static", DIST)
    # The contact card format requires Windows line endings. The page adds the email address to its own copy.
    card = env.get_template("contact.vcf").render(page=page).strip().replace("\n", "\r\n") + "\r\n"
    (DIST / "contact.vcf").write_bytes(card.encode("utf-8"))
    for name in ("index.html", "404.html"):
        text = env.get_template(name).render(page=page, updated=last_updated(), card=card)
        (DIST / name).write_text(text, encoding="utf-8", newline="\n")
    # The page's older address, kept so existing links still work.
    (DIST / "samspotting").mkdir()
    shutil.copy(DIST / "index.html", DIST / "samspotting" / "index.html")
    print("Built dist/")


if __name__ == "__main__":
    main()
