"""Zeitplan im eigenen Programm.

Ein Scheduler ist ein Wecker im Programm: er ruft eine Funktion zu einer
Uhrzeit auf, solange das Programm läuft. GitHub Actions ist der andere Weg
und läuft auch, wenn dein Rechner aus ist. Beide Wege stehen im Kapitel
Automationen.
"""

from __future__ import annotations

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.cron import CronTrigger

from orchestrator.service import Orchestrator


def job_plan() -> list[dict]:
    return [
        {
            "id": "morning_brief",
            "cron": "0 7 * * *",
            "agent": "research",
            "task": "Fasse in drei Sätzen zusammen, was ein Orchestrator tut.",
        },
        {
            "id": "daily_paper_check",
            "cron": "30 7 * * *",
            "agent": "paper_trader",
            "task": "Täglicher Papiertest mit den Beispieldaten.",
        },
    ]


def create_scheduler(orchestrator: Orchestrator | None = None) -> BackgroundScheduler:
    runner = orchestrator or Orchestrator()
    scheduler = BackgroundScheduler(timezone="UTC")
    for plan in job_plan():
        scheduler.add_job(
            runner.handle,
            CronTrigger.from_crontab(plan["cron"]),
            kwargs={"task": plan["task"], "agent": plan["agent"]},
            id=plan["id"],
            replace_existing=True,
        )
    return scheduler
