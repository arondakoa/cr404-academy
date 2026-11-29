"""Der Orchestrator nimmt eine Aufgabe an und gibt sie weiter.

Orchestrator heißt so viel wie Werkstattleitung: er erledigt die Facharbeit
nicht selbst, sondern sorgt dafür, dass die passende Person sie bekommt.
"""

from __future__ import annotations

from agents.base_agent import AgentResult, BaseAgent
from orchestrator.registry import default_agents
from orchestrator.router import Router


class Orchestrator:
    def __init__(self, agents: dict[str, BaseAgent] | None = None) -> None:
        self.agents = agents or default_agents()
        self.router = Router(self.agents)

    def handle(self, task: str, agent: str | None = None) -> AgentResult:
        if not task or not str(task).strip():
            raise ValueError(
                "Die Aufgabe ist leer. Schreibe einen Satz, was getan werden soll."
            )
        chosen = self.router.choose(task, agent)
        result = chosen.run(task)
        result.data = {**result.data, "routed_to": chosen.name}
        return result
