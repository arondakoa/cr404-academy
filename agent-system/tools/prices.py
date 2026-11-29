"""Beispieldaten für den Papiertest. Es gibt keinen Börsen-Aufruf."""

from __future__ import annotations

import json

from config import ROOT

FIXTURE = ROOT / "fixtures" / "prices.json"


def load_prices() -> dict:
    if not FIXTURE.exists():
        raise FileNotFoundError(f"Beispieldatei fehlt: {FIXTURE}")
    data = json.loads(FIXTURE.read_text(encoding="utf-8"))
    prices = data.get("prices")
    if not isinstance(prices, list) or len(prices) < 5:
        raise ValueError("Die Beispieldatei braucht mindestens fünf Preise.")
    data["prices"] = [float(price) for price in prices]
    return data
