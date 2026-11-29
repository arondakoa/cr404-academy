"""Recherche-Agent: erklärt und kann eine lokale Notiz legen."""

from __future__ import annotations

from agents.base_agent import AgentResult, BaseAgent
from agents.llm import ToolCall
from tools.notes import NotesStore


class ResearchAgent(BaseAgent):
    name = "research"
    prompt_name = "research"

    def __init__(self, llm=None, notes: NotesStore | None = None) -> None:
        super().__init__(llm=llm)
        self.notes = notes or NotesStore()

    def tool_schemas(self) -> list[dict]:
        return [
            {
                "name": "save_note",
                "description": "Speichert einen Satz in der lokalen Notizdatei.",
                "parameters": {
                    "type": "object",
                    "properties": {"text": {"type": "string"}},
                    "required": ["text"],
                },
            },
            {
                "name": "search_notes",
                "description": "Sucht in den lokalen Notizen nach passenden Wörtern.",
                "parameters": {
                    "type": "object",
                    "properties": {"query": {"type": "string"}},
                    "required": ["query"],
                },
            },
        ]

    def dispatch_tool(self, call: ToolCall) -> str:
        if call.name == "save_note":
            text = str(call.arguments.get("text", "")).strip()
            self.notes.add(text)
            return "Gespeichert. Die Notiz bleibt auf diesem Rechner."
        if call.name == "search_notes":
            found = self.notes.search(str(call.arguments.get("query", "")))
            if not found:
                return "Keine passende Notiz."
            return " | ".join(found)
        return super().dispatch_tool(call)

    def run(self, task: str) -> AgentResult:
        if not task.strip():
            raise ValueError("Die Aufgabe ist leer.")
        text = self.complete_with_tools(task)
        return AgentResult(
            agent=self.name,
            summary=text,
            details=text,
            needs_human=False,
            data={"provider": getattr(self.llm, "name", "unknown")},
        )
