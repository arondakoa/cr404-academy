"""Einstellungen für das Lernbeispiel.

Geheimnisse stehen nur in der Umgebung oder in einer lokalen Datei ``.env``.
Der Programmcode enthält keine Schlüssel.
"""

from __future__ import annotations

import os
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parent


def load_env() -> None:
    """Lädt ``.env``, falls sie existiert. Schon gesetzte Werte bleiben."""
    env_file = ROOT / ".env"
    if env_file.exists():
        load_dotenv(env_file, override=False)


def trading_mode() -> str:
    return os.getenv("TRADING_MODE", "paper").strip().lower() or "paper"


def llm_provider() -> str:
    return os.getenv("LLM_PROVIDER", "stub").strip().lower() or "stub"


def output_dir() -> Path:
    raw = os.getenv("OUTPUT_DIR")
    return Path(raw) if raw else ROOT / "data" / "outputs"
