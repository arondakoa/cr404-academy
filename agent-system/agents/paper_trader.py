"""Papiertest mit Beispieldaten. Es wird keine Börse kontaktiert."""

from __future__ import annotations

from agents.base_agent import AgentResult, BaseAgent
from tools.prices import load_prices
from tools.safety import assert_paper_mode


def averages(prices: list[float]) -> tuple[float, float]:
    """Kurzer und langer Durchschnitt.

    Ein Durchschnitt ist die Summe geteilt durch die Anzahl. Der kurze
    schaut auf die letzten drei Werte, der lange auf die letzten fünf.
    """
    if len(prices) < 5:
        raise ValueError("Mindestens fünf Preise werden gebraucht.")
    short = sum(prices[-3:]) / 3
    long = sum(prices[-5:]) / 5
    return short, long


def build_paper_report(prices: list[float], symbol: str = "DEMO-COIN") -> dict:
    assert_paper_mode()
    short, long = averages(prices)
    last = prices[-1]
    if short > long:
        side = "buy"
        quantity = 1
        meaning = (
            "Der Durchschnitt der letzten drei Beispielpreise liegt über "
            "dem Durchschnitt der letzten fünf. Im Heft wäre das ein simulierter Kauf."
        )
    else:
        side = "hold"
        quantity = 0
        meaning = (
            "Der kurze Durchschnitt liegt nicht über dem langen. "
            "Im Heft steht: abwarten. Auch das ist nur eine Übung."
        )
    return {
        "mode": "paper",
        "symbol": symbol,
        "side": side,
        "quantity": quantity,
        "price": last,
        "short_average": round(short, 2),
        "long_average": round(long, 2),
        "sent_to_exchange": False,
        "order_sent": False,
        "meaning": meaning,
        "disclaimer": (
            "Keine Anlageberatung. Vergangene Zahlen sagen nichts über die Zukunft. "
            "Es wurde keine Börse kontaktiert und kein echtes Geld bewegt."
        ),
    }


class PaperTrader(BaseAgent):
    name = "paper_trader"
    prompt_name = "paper_trader"

    def run(self, task: str) -> AgentResult:
        assert_paper_mode()
        fixture = load_prices()
        report = build_paper_report(
            list(fixture["prices"]),
            symbol=str(fixture.get("symbol", "DEMO-COIN")),
        )
        summary = f"Papiertest {report['symbol']}: {report['side']} (nichts gesendet)"
        details = (
            f"{report['meaning']}\n"
            f"Kurzer Durchschnitt: {report['short_average']}. "
            f"Langer Durchschnitt: {report['long_average']}. "
            f"Letzter Beispielpreis: {report['price']}.\n"
            f"{report['disclaimer']}\n"
            f"Rolle aus dem System-Prompt: {self.system_prompt.splitlines()[0]}\n"
            f"Aufgabe: {task.strip() or 'Papiertest'}"
        )
        return AgentResult(
            agent=self.name,
            summary=summary,
            details=details,
            needs_human=False,
            data=report,
        )
