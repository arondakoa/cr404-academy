"""Schutzregeln, die das Beispiel klein und ungefährlich halten."""

from __future__ import annotations

import os


def assert_paper_mode() -> None:
    """Stoppt, sobald jemand den Papiertest verlassen will.

    Ein Papiertest (Paper Trading) schreibt eine Übung in ein lokales Heft.
    Es geht dabei keine Bestellung an eine Börse.
    """
    mode = os.getenv("TRADING_MODE", "paper").strip().lower() or "paper"
    if mode != "paper":
        raise PermissionError(
            "Dieses Beispiel führt nur einen Papiertest aus. "
            "Setze TRADING_MODE=paper. Echte Aufträge sind hier nicht eingebaut."
        )
