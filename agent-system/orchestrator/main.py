"""Startpunkt: ``python -m orchestrator.main --demo``."""

from __future__ import annotations

import argparse
import json

from config import load_env, output_dir
from notifications.preview import console_message
from orchestrator.service import Orchestrator
from orchestrator.webhook import serve


DEMO_TASKS = (
    ("research", "Erkläre in einfachen Worten, was ein Orchestrator macht."),
    ("content_draft", "Schreibe einen kurzen Entwurf über mein Lernprojekt."),
    ("paper_trader", "Mach einen Papiertest mit den Beispieldaten."),
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="CR404 Nexus Academy: kleines Multi-Agenten-Beispiel."
    )
    parser.add_argument("--demo", action="store_true", help="Drei Übungsaufgaben zeigen.")
    parser.add_argument("--task", default="", help="Ein Satz als Aufgabe.")
    parser.add_argument("--agent", default="", help="research, content_draft oder paper_trader.")
    parser.add_argument(
        "--serve",
        action="store_true",
        help="Webhook nur auf 127.0.0.1 starten.",
    )
    parser.add_argument("--port", type=int, default=8787)
    return parser


def main(argv: list[str] | None = None) -> int:
    load_env()
    args = build_parser().parse_args(argv)
    if args.serve:
        server = serve("127.0.0.1", args.port)
        print(f"Webhook hört auf http://127.0.0.1:{args.port}/run")
        print("Beenden mit Strg+C. Es ist nichts öffentlich erreichbar.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nWebhook beendet.")
        finally:
            server.server_close()
        return 0

    orchestrator = Orchestrator()
    if args.demo:
        tasks = DEMO_TASKS
    elif args.task:
        tasks = ((args.agent or None, args.task),)
    else:
        print("Nutze --demo, --task \"...\" oder --serve.")
        return 2

    results = []
    for agent, task in tasks:
        result = orchestrator.handle(task, agent or None)
        print(console_message(result))
        print("-" * 40)
        results.append(result.to_dict())

    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "last_run.json").write_text(
        json.dumps(results, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
