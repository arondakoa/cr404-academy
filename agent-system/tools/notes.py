"""Lokale Notizen: das kleinste Gedächtnis, bevor eine Suche mit RAG kommt.

RAG (Retrieval Augmented Generation) heißt: du suchst zuerst passende
Textstücke und gibst nur diese dem Sprachmodell. Hier reicht eine Wortsuche
in einer JSON-Datei, damit du den Gedanken ohne extra Dienst siehst.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from config import ROOT


class NotesStore:
    def __init__(self, path: Path | None = None) -> None:
        if path is not None:
            self.path = Path(path)
        else:
            raw = os.getenv("NOTES_PATH")
            self.path = Path(raw) if raw else ROOT / "data" / "notes.json"

    def load(self) -> list[dict]:
        if not self.path.exists():
            return []
        data = json.loads(self.path.read_text(encoding="utf-8"))
        if not isinstance(data, list):
            raise ValueError("Die Notizdatei muss eine Liste sein.")
        return data

    def add(self, text: str) -> dict:
        clean = text.strip()
        if not clean:
            raise ValueError("Leere Notizen werden nicht gespeichert.")
        notes = self.load()
        note = {"text": clean}
        notes.append(note)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(notes, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        return note

    def search(self, query: str, limit: int = 3) -> list[str]:
        words = [word for word in query.lower().split() if len(word) > 2]
        scored: list[tuple[int, str]] = []
        for note in self.load():
            text = str(note.get("text", ""))
            haystack = text.lower()
            score = sum(1 for word in words if word in haystack)
            if score:
                scored.append((score, text))
        scored.sort(key=lambda item: item[0], reverse=True)
        return [text for _, text in scored[:limit]]
