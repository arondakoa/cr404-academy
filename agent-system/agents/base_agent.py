"""Gemeinsame Form eines Agenten.

Ein Agent ist hier ein kleines Programm mit einer Rolle, einem Auftragstext
(System-Prompt) und optionalen Werkzeugen. Der System-Prompt ist die
Stellenbeschreibung: was die Rolle tun soll und was sie lassen soll.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path

from agents.llm import LLMResponse, ToolCall, build_llm
from config import ROOT


@dataclass
class AgentResult:
    agent: str
    summary: str
    details: str
    data: dict = field(default_factory=dict)
    needs_human: bool = False

    def to_dict(self) -> dict:
        return {
            "agent": self.agent,
            "summary": self.summary,
            "details": self.details,
            "data": self.data,
            "needs_human": self.needs_human,
        }


def load_prompt(name: str) -> str:
    path = ROOT / "prompts" / f"{name}.txt"
    if not path.exists():
        raise FileNotFoundError(f"System-Prompt fehlt: {path}")
    return path.read_text(encoding="utf-8").strip()


class BaseAgent:
    name = "base"
    prompt_name = "research"

    def __init__(self, llm=None) -> None:
        self.llm = llm or build_llm()
        self.system_prompt = load_prompt(self.prompt_name)

    def tool_schemas(self) -> list[dict]:
        return []

    def dispatch_tool(self, call: ToolCall) -> str:
        return f"Unbekanntes Werkzeug: {call.name}"

    def complete_with_tools(self, task: str) -> str:
        messages: list[dict] = [{"role": "user", "content": task.strip()}]
        tools = self.tool_schemas()
        for _ in range(4):
            response: LLMResponse = self.llm.complete(
                self.system_prompt,
                messages,
                tools or None,
            )
            if not response.tool_calls:
                return response.text.strip()
            messages.append(
                {
                    "role": "assistant",
                    "content": response.text,
                    "tool_calls": [call.name for call in response.tool_calls],
                }
            )
            for call in response.tool_calls:
                messages.append(
                    {
                        "role": "tool",
                        "name": call.name,
                        "content": self.dispatch_tool(call),
                    }
                )
        return "Zu viele Werkzeug-Runden. Ich stoppe, damit nichts im Kreis läuft."

    def run(self, task: str) -> AgentResult:
        raise NotImplementedError


def prompt_path(name: str) -> Path:
    return ROOT / "prompts" / f"{name}.txt"
