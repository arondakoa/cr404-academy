"""Anbindung an ein Sprachmodell.

Ein Sprachmodell ist ein Dienst, der aus einem Auftrag einen Text macht.
Ohne Schlüssel nutzt dieses Projekt ein Übungsmodell. Es kostet nichts und
verlässt den Rechner nicht. So siehst du den Ablauf, bevor du einen Anbieter
bezahlst.
"""

from __future__ import annotations

import json
import os
import urllib.request
from dataclasses import dataclass, field

from config import llm_provider


@dataclass
class ToolCall:
    name: str
    arguments: dict


@dataclass
class LLMResponse:
    text: str
    tool_calls: list[ToolCall] = field(default_factory=list)


class StubLLM:
    """Übungsmodell: feste, nachvollziehbare Antworten."""

    name = "stub"

    def complete(
        self,
        system: str,
        messages: list[dict],
        tools: list[dict] | None = None,
    ) -> LLMResponse:
        del system, tools
        last = messages[-1] if messages else {"role": "user", "content": ""}
        if last.get("role") == "tool":
            return LLMResponse(
                text=(
                    "Übungsmodell: Die lokale Notiz ist abgelegt. "
                    "Es wurde nichts veröffentlicht und nichts gekauft. "
                    + str(last.get("content", ""))
                )
            )
        user_text = _last_user_text(messages)
        lowered = user_text.lower()
        if any(word in lowered for word in ("merke", "notiz", "speicher")):
            return LLMResponse(
                text="",
                tool_calls=[ToolCall(name="save_note", arguments={"text": user_text})],
            )
        return LLMResponse(
            text=(
                "Übungsmodell: Ich rufe kein echtes Sprachmodell auf. "
                "Deine Aufgabe war: "
                + user_text.strip()
            )
        )


class AnthropicLLM:
    """Text-Antwort über die HTTP-Schnittstelle von Anthropic.

    Werkzeug-Runden übst du mit dem Übungsmodell. Dieser Client holt nur Text,
    damit der erste bezahlte Aufruf klein bleibt.
    """

    name = "anthropic"

    def complete(
        self,
        system: str,
        messages: list[dict],
        tools: list[dict] | None = None,
    ) -> LLMResponse:
        del tools
        key = os.getenv("ANTHROPIC_API_KEY", "")
        _require_real_key(key, "ANTHROPIC_API_KEY")
        model = os.getenv("ANTHROPIC_MODEL", "your-anthropic-model-name")
        payload = {
            "model": model,
            "max_tokens": int(os.getenv("LLM_MAX_TOKENS", "400")),
            "system": system,
            "messages": [
                {"role": "user", "content": _last_user_text(messages) or "Sag kurz Hallo."}
            ],
        }
        request = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "content-type": "application/json",
                "x-api-key": key,
                "anthropic-version": "2023-06-01",
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            body = json.loads(response.read().decode("utf-8"))
        parts = [
            block.get("text", "")
            for block in body.get("content", [])
            if isinstance(block, dict) and block.get("type") == "text"
        ]
        return LLMResponse(text="".join(parts).strip())


class OpenAILLM:
    """Text-Antwort über die HTTP-Schnittstelle von OpenAI."""

    name = "openai"

    def complete(
        self,
        system: str,
        messages: list[dict],
        tools: list[dict] | None = None,
    ) -> LLMResponse:
        del tools
        key = os.getenv("OPENAI_API_KEY", "")
        _require_real_key(key, "OPENAI_API_KEY")
        model = os.getenv("OPENAI_MODEL", "your-openai-model-name")
        payload = {
            "model": model,
            "max_tokens": int(os.getenv("LLM_MAX_TOKENS", "400")),
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": _last_user_text(messages) or "Sag kurz Hallo."},
            ],
        }
        request = urllib.request.Request(
            "https://api.openai.com/v1/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "content-type": "application/json",
                "authorization": f"Bearer {key}",
            },
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=30) as response:
            body = json.loads(response.read().decode("utf-8"))
        text = body["choices"][0]["message"]["content"]
        return LLMResponse(text=str(text).strip())


def build_llm(provider: str | None = None):
    chosen = (provider or llm_provider()).strip().lower()
    if chosen in {"", "stub"}:
        return StubLLM()
    if chosen == "anthropic":
        return AnthropicLLM()
    if chosen == "openai":
        return OpenAILLM()
    raise ValueError(
        "LLM_PROVIDER muss stub, anthropic oder openai sein. "
        f"Gelesen wurde: {chosen}."
    )


def _require_real_key(key: str, name: str) -> None:
    if not key or key.startswith("your-"):
        raise RuntimeError(
            f"Kein echter {name}. Für den Anfang reicht LLM_PROVIDER=stub."
        )


def _last_user_text(messages: list[dict]) -> str:
    for message in reversed(messages):
        if message.get("role") == "user":
            return str(message.get("content", ""))
    return ""
