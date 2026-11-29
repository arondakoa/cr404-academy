"""Anzeigen statt Versand.

Eine Benachrichtigung ist eine Nachricht an dich. In diesem Beispiel bleibt
sie auf dem Bildschirm. E-Mail und Chat sind vorbereitet als Vorschau, damit
du siehst, wohin sie später gehen könnten. Verschickt wird nichts.
"""

from __future__ import annotations

from agents.base_agent import AgentResult


def console_message(result: AgentResult) -> str:
    if result.needs_human:
        head = "FREIGABE NÖTIG. Nichts wurde veröffentlicht."
    else:
        head = "Nur eine Anzeige. Nichts wurde verschickt."
    return f"{head}\nAgent: {result.agent}\n{result.summary}\n\n{result.details}"


def email_preview(result: AgentResult) -> dict:
    return {
        "from": "you@example.com",
        "to": "you@example.com",
        "host": "mail.example.com",
        "sent": False,
        "reason": (
            "Versand ist aus. Du kopierst den Text selbst, wenn du ihn verschicken willst."
        ),
        "subject": f"Entwurf von {result.agent}",
        "body": result.details,
    }
