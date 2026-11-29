"""Die Weiche: welcher Agent bekommt diese Aufgabe?"""

from __future__ import annotations

from agents.base_agent import BaseAgent


class Router:
    def __init__(self, agents: dict[str, BaseAgent]) -> None:
        self.agents = agents

    def choose(self, task: str, agent: str | None = None) -> BaseAgent:
        if agent:
            key = agent.strip()
            if key not in self.agents:
                known = ", ".join(sorted(self.agents))
                raise KeyError(f"Unbekannter Agent '{key}'. Bekannt sind: {known}.")
            return self.agents[key]
        lowered = task.lower()
        rules = (
            ("paper_trader", ("papier", "paper", "demo-coin", "papiertest")),
            ("content_draft", ("entwurf", "newsletter", "caption", "veröffentlich")),
        )
        for name, words in rules:
            if any(word in lowered for word in words):
                return self.agents[name]
        return self.agents["research"]
