"""Kleiner lokaler Empfänger für n8n.

Ein Webhook ist eine Adresse, an die ein anderes Programm eine Nachricht
schickt. Dieser Empfänger hört nur auf 127.0.0.1, also nur auf dem eigenen
Rechner, und startet dann denselben Orchestrator wie die Kommandozeile.
"""

from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from orchestrator.service import Orchestrator


class AgentHandler(BaseHTTPRequestHandler):
    server_version = "AcademyWebhook/0.1"

    def log_message(self, fmt: str, *args) -> None:
        return

    def do_POST(self) -> None:  # noqa: N802 - Name kommt aus der Standardbibliothek
        if self.path.split("?", 1)[0] != "/run":
            self._send(404, {"error": "Unbekannter Pfad. Nutze /run."})
            return
        length = int(self.headers.get("Content-Length", "0") or "0")
        if length > 100_000:
            self._send(413, {"error": "Die Nachricht ist zu groß."})
            return
        raw = self.rfile.read(length) if length else b"{}"
        try:
            body = json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            self._send(400, {"error": "Der Körper ist kein JSON."})
            return
        if not isinstance(body, dict):
            self._send(400, {"error": "JSON muss ein Objekt sein."})
            return
        try:
            result = self.server.orchestrator.handle(  # type: ignore[attr-defined]
                str(body.get("task", "")),
                body.get("agent"),
            )
        except (ValueError, KeyError, PermissionError) as exc:
            self._send(400, {"error": str(exc)})
            return
        self._send(200, result.to_dict())

    def _send(self, status: int, payload: dict) -> None:
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


def serve(host: str = "127.0.0.1", port: int = 8787) -> ThreadingHTTPServer:
    if host not in {"127.0.0.1", "localhost"}:
        raise PermissionError(
            "Der Lern-Webhook bleibt auf diesem Rechner. Nutze 127.0.0.1."
        )
    server = ThreadingHTTPServer((host, port), AgentHandler)
    server.orchestrator = Orchestrator()  # type: ignore[attr-defined]
    return server
