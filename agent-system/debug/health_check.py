"""Kleiner Gesundheitscheck, bevor du weiterbaust.

Debug heißt: du schaust nach, ob das System in einem brauchbaren Zustand ist,
bevor du an den Einzelheiten suchst.
"""

from __future__ import annotations

import sys

from config import ROOT, trading_mode
from tools.safety import assert_paper_mode


REQUIRED_PROMPTS = ("research", "content_draft", "paper_trader")


def problems() -> list[str]:
    found: list[str] = []
    if sys.version_info < (3, 10):
        found.append("Python 3.10 oder neuer wird gebraucht.")
    try:
        assert_paper_mode()
    except PermissionError as exc:
        found.append(str(exc))
    if trading_mode() != "paper":
        found.append("TRADING_MODE steht nicht auf paper.")
    for name in REQUIRED_PROMPTS:
        path = ROOT / "prompts" / f"{name}.txt"
        if not path.exists():
            found.append(f"System-Prompt fehlt: {path.name}")
    if not (ROOT / ".env.example").exists():
        found.append(".env.example fehlt.")
    if not (ROOT / "fixtures" / "prices.json").exists():
        found.append("fixtures/prices.json fehlt.")
    gitignores = [ROOT / ".gitignore", ROOT.parent / ".gitignore"]
    if not any(path.exists() and ".env" in path.read_text(encoding="utf-8") for path in gitignores):
        found.append("Die .gitignore sollte .env enthalten.")
    return found


def main() -> int:
    found = problems()
    if found:
        print("Gesundheitscheck: es gibt offene Punkte.")
        for item in found:
            print(f"- {item}")
        return 1
    print("Gesundheitscheck: in Ordnung.")
    print("Papiertest ist an. Die drei System-Prompts liegen bereit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
