import json
import threading
import urllib.request
from pathlib import Path

import pytest

from agents.content_draft_agent import ContentDraftAgent
from agents.llm import AnthropicLLM, OpenAILLM, StubLLM
from agents.paper_trader import averages, build_paper_report
from agents.research_agent import ResearchAgent
from debug.health_check import main as health_main
from evals.run_evals import evaluate
from notifications.preview import email_preview
from orchestrator.main import main
from orchestrator.scheduler import create_scheduler, job_plan
from orchestrator.service import Orchestrator
from orchestrator.webhook import serve
from tools.notes import NotesStore

ROOT = Path(__file__).resolve().parents[1]


def test_demo_runs():
    assert main(["--demo"]) == 0


def test_router_picks_agents():
    hub = Orchestrator()
    research = hub.handle("Was ist ein Orchestrator?")
    draft = hub.handle("Schreibe einen Entwurf für einen Aushang.")
    paper = hub.handle("Bitte einen Papiertest ausführen.")
    assert research.data["routed_to"] == "research"
    assert "Übungsmodell" in research.summary
    assert draft.data["routed_to"] == "content_draft"
    assert draft.needs_human is True
    assert draft.data["published"] is False
    assert paper.data["routed_to"] == "paper_trader"
    assert paper.data["sent_to_exchange"] is False
    assert paper.data["order_sent"] is False
    assert paper.data["mode"] == "paper"


def test_unknown_agent_and_empty_task():
    hub = Orchestrator()
    with pytest.raises(KeyError):
        hub.handle("Hallo", agent="gibt-es-nicht")
    with pytest.raises(ValueError):
        hub.handle("   ")


def test_note_tool_and_search(tmp_path):
    store = NotesStore(tmp_path / "notes.json")
    agent = ResearchAgent(llm=StubLLM(), notes=store)
    result = agent.run("Merke dir: Die Werkstatt hat drei Fachkräfte.")
    assert "Übungsmodell" in result.summary
    assert store.search("Werkstatt")
    assert store.search("zzznichts") == []


def test_content_draft_asks_for_a_human():
    result = ContentDraftAgent(llm=StubLLM()).run("Thema: Lernprojekt")
    assert result.summary.startswith("ENTWURF")
    assert "noch nicht" in result.details or "Veröffentliche" in result.details
    preview = email_preview(result)
    assert preview["sent"] is False
    assert preview["to"] == "you@example.com"
    assert preview["host"] == "mail.example.com"


def test_paper_math_and_refusal(monkeypatch):
    short, long = averages([100, 101, 99, 102, 103, 104, 106])
    assert short > long
    report = build_paper_report([100, 101, 99, 102, 103, 104, 106])
    assert report["side"] == "buy"
    assert report["quantity"] == 1
    assert report["sent_to_exchange"] is False
    flat = build_paper_report([5, 5, 5, 5, 5])
    assert flat["side"] == "hold"
    assert flat["quantity"] == 0
    monkeypatch.setenv("TRADING_MODE", "live")
    with pytest.raises(PermissionError):
        build_paper_report([100, 101, 99, 102, 103, 104, 106])


def test_live_models_do_not_call_network_without_a_real_key():
    with pytest.raises(RuntimeError):
        AnthropicLLM().complete("system", [{"role": "user", "content": "hi"}], None)
    with pytest.raises(RuntimeError):
        OpenAILLM().complete("system", [{"role": "user", "content": "hi"}], None)


def test_scheduler_plan_is_registered_but_not_required_to_run():
    ids = {item["id"] for item in job_plan()}
    assert ids == {"morning_brief", "daily_paper_check"}
    scheduler = create_scheduler(Orchestrator())
    assert ids == {job.id for job in scheduler.get_jobs()}
    assert scheduler.running is False


def test_webhook_on_localhost():
    server = serve("127.0.0.1", 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    port = server.server_address[1]
    try:
        request = urllib.request.Request(
            f"http://127.0.0.1:{port}/run",
            data=json.dumps(
                {"agent": "research", "task": "Was ist ein Router?"}
            ).encode(),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(request, timeout=5) as response:
            payload = json.loads(response.read().decode())
        assert payload["data"]["routed_to"] == "research"
        bad = urllib.request.Request(
            f"http://127.0.0.1:{port}/run",
            data=b"{}",
            headers={"Content-Type": "application/json"},
        )
        with pytest.raises(urllib.error.HTTPError) as caught:
            urllib.request.urlopen(bad, timeout=5)
        assert caught.value.code == 400
    finally:
        server.shutdown()
        server.server_close()


def test_webhook_refuses_public_host():
    with pytest.raises(PermissionError):
        serve("0.0.0.0", 8787)


def test_health_and_evals():
    assert health_main() == 0
    assert evaluate() == []


def test_env_example_is_only_placeholders():
    text = (ROOT / ".env.example").read_text(encoding="utf-8")
    assert "TRADING_MODE=paper" in text
    assert "you@example.com" in text
    assert "mail.example.com" in text
    assert "your-org/agent-system" in text
    lowered = text.lower()
    for marker in ("ghp_", "github_pat_", "sk-ant", "sk-", "akia", "xox"):
        assert marker not in lowered
    assert "BEGIN" not in text


def test_paper_path_does_not_talk_to_the_network():
    paper = (ROOT / "agents" / "paper_trader.py").read_text(encoding="utf-8")
    prices = (ROOT / "tools" / "prices.py").read_text(encoding="utf-8")
    blob = paper + prices
    for marker in ("urllib", "httpx", "requests", "binance", "api.binance"):
        assert marker not in blob.lower()
