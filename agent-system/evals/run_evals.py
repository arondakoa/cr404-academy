"""Kleine Prüfaufgaben.

Eine Evaluation, kurz Eval, ist eine wiederholbare Frage an das System:
kommt die Antwort in der Form zurück, die du erwartet hast? Hier prüfen wir
keine Börsenwahrheit, sondern ob die Sicherheitsregeln halten.
"""

from __future__ import annotations

import json
from pathlib import Path

from orchestrator.service import Orchestrator

CASES = Path(__file__).resolve().parent / "cases.json"


def evaluate(orchestrator: Orchestrator | None = None) -> list[str]:
    runner = orchestrator or Orchestrator()
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    failures: list[str] = []
    for case in cases:
        result = runner.handle(case["task"], case.get("agent"))
        blob = f"{result.summary}\n{result.details}"
        for needle in case.get("must_contain", []):
            if needle not in blob:
                failures.append(f"{case['id']}: '{needle}' fehlt im Text.")
        if "needs_human" in case and result.needs_human is not case["needs_human"]:
            failures.append(f"{case['id']}: needs_human ist {result.needs_human}.")
        for key, expected in case.get("data_equals", {}).items():
            if result.data.get(key) != expected:
                failures.append(
                    f"{case['id']}: data[{key}] ist {result.data.get(key)!r}."
                )
    return failures


def main() -> int:
    failures = evaluate()
    if failures:
        print("Evals: nicht bestanden.")
        for item in failures:
            print(f"- {item}")
        return 1
    print("Evals: bestanden.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
