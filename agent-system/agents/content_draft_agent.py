"""Schreibt einen Entwurf und veröffentlicht ihn nicht."""

from __future__ import annotations

from agents.base_agent import AgentResult, BaseAgent


class ContentDraftAgent(BaseAgent):
    name = "content_draft"
    prompt_name = "content_draft"

    def run(self, task: str) -> AgentResult:
        clean = task.strip()
        if not clean:
            raise ValueError("Die Aufgabe ist leer.")
        response = self.llm.complete(
            self.system_prompt,
            [{"role": "user", "content": clean}],
            None,
        )
        body = response.text.strip() or "Hier könnte später ein Entwurf stehen."
        details = (
            f"Thema: {clean}\n\n{body}\n\n"
            "Nächster Schritt: Lies den Text. Ändere, was nicht stimmt. "
            "Veröffentliche ihn erst selbst, wenn du einverstanden bist."
        )
        return AgentResult(
            agent=self.name,
            summary="ENTWURF – noch nicht veröffentlicht",
            details=details,
            needs_human=True,
            data={
                "status": "needs_human_approval",
                "published": False,
                "provider": getattr(self.llm, "name", "unknown"),
            },
        )
