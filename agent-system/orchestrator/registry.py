"""Hier meldest du Agenten an. Eine neue Idee bekommt eine Zeile."""

from __future__ import annotations

from agents.base_agent import BaseAgent
from agents.content_draft_agent import ContentDraftAgent
from agents.paper_trader import PaperTrader
from agents.research_agent import ResearchAgent


def default_agents() -> dict[str, BaseAgent]:
    return {
        "research": ResearchAgent(),
        "content_draft": ContentDraftAgent(),
        "paper_trader": PaperTrader(),
    }
