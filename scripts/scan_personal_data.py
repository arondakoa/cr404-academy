#!/usr/bin/env python3
"""Sucht nach persönlichen Daten, die nicht in dieses Lern-Repo gehören.

Die Suchbegriffe werden im Code zusammengesetzt, damit diese Datei selbst
keinen Treffer erzeugt.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

USERNAME = "aronda" + "koa"
BARE_DOMAIN = "pew" + "eez"
BANNED = (
    "@" + BARE_DOMAIN,
    BARE_DOMAIN + ".cloud",
    BARE_DOMAIN,
    "aronda" + "kota",
    USERNAME + "/",
)
SKIP_DIRS = {
    ".git",
    "node_modules",
    "dist",
    "__pycache__",
    ".venv",
    "venv",
    ".pytest_cache",
    ".mypy_cache",
}
TEXT_SUFFIXES = {
    ".py",
    ".md",
    ".txt",
    ".json",
    ".yml",
    ".yaml",
    ".toml",
    ".html",
    ".css",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".example",
    ".gitignore",
    ".env",
    "",
}


def is_credit_file(path: Path, root: Path) -> bool:
    return path.resolve() == (root / "README.md").resolve()


# Das öffentliche Repository dieser Academy darf genannt werden (Klon-Adresse).
PUBLIC_REPO = "github.com/" + USERNAME + "/cr404-academy"


def strip_public_repo(line: str) -> str:
    return re.sub(re.escape(PUBLIC_REPO) + r"(\.git)?", "", line, flags=re.IGNORECASE)


def is_public_github_profile_line(line: str) -> bool:
    """Erlaubt nur die nackte Profil-URL, keinen Pfad in ein Repository."""
    lowered = line.lower()
    profile = ("https://github.com/" + USERNAME).lower()
    if profile not in lowered:
        return False
    if (USERNAME + "/").lower() in lowered:
        return False
    return USERNAME.lower() not in lowered.replace(profile, "")


def iter_files(root: Path):
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES and path.name not in {
            "LICENSE",
            "NOTICE",
            "Dockerfile",
            ".gitignore",
            ".env.example",
            "vercel.json",
        }:
            continue
        yield path


def scan(root: Path) -> list[str]:
    findings: list[str] = []
    for path in iter_files(root):
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        credit = is_credit_file(path, root)
        for line_number, line in enumerate(text.splitlines(), start=1):
            line = strip_public_repo(line)
            if is_public_github_profile_line(line):
                continue
            lowered = line.lower()
            for needle in BANNED:
                if needle.lower() in lowered:
                    findings.append(f"{path.relative_to(root)}:{line_number}: unzulässiges Muster")
                    break
            else:
                if USERNAME.lower() in lowered and not credit:
                    findings.append(
                        f"{path.relative_to(root)}:{line_number}: Nutzername nur im README-Credit"
                    )
    return findings


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    findings = scan(root)
    if findings:
        print("Persönliche Daten gefunden:")
        print("\n".join(findings))
        return 1
    print("Persönliche Daten: keine Treffer.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
