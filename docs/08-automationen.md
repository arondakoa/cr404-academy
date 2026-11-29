# Automationen

Eine Automation wiederholt einen Schritt, ohne dass du ihn jedes Mal tippst. In dieser Werkstatt gibt es drei Orte dafür. Alle drei lassen den Menschen bei Entwürfen in der Freigabe, und alle drei bleiben beim Papiertest.

## GitHub Actions und Cron

GitHub Actions führt Befehle auf einem Rechner von GitHub aus, wenn etwas passiert: ein Push, ein Klick oder eine Uhrzeit. Ein Push ist das Hochladen deiner Commits. Die Uhrzeit schreibst du als Cron. Cron ist eine Zeile mit fünf Feldern: Minute, Stunde, Tag, Monat, Wochentag. Die Zeiten gelten in UTC.

Die Syntax der Workflow-Dateien steht in der [Workflow-Syntax](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax). Welche Ereignisse es gibt, steht bei den [Events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows). Geheimnisse, die ein Workflow braucht, gehören in die Ablage von GitHub und nicht in die Datei. Die Anleitung heißt [Secrets in Workflows](https://docs.github.com/en/actions/how-tos/write-workflows/choose-what-workflows-do/use-secrets).

Dieses Lern-Repository enthält einen aktiven Workflow nur für Bau, Tests und die Suche nach Geheimnissen. Der tägliche Papiertest ist ein Beispiel und liegt absichtlich nicht im aktiven Ordner:

`agent-system/examples/github/daily_paper_check.yml`

Er holt das Repo, installiert die Pakete und startet den Papiertest mit `LLM_PROVIDER=stub` und `TRADING_MODE=paper`. Oben steht `permissions: contents: read`. Das ist die kleinste Erlaubnis: der Lauf darf lesen, er darf das Repository nicht verändern. Kopiere die Datei erst nach `.github/workflows/`, wenn du den Wecker wirklich willst. Solange der Anbieter nicht angeschlossen ist, entstehen keine Modell-Kosten.

Wenn dein Repository nur aus dem Ordner `agent-system` besteht, nimm in der Datei die Vorsilbe `agent-system/` aus den Pfaden.

## APScheduler

APScheduler ist derselbe Gedanke, nur auf deinem Rechner und nur, solange das Programm offen ist. Die Doku ist der [User Guide](https://apscheduler.readthedocs.io/en/3.x/userguide.html). `job_plan()` in `orchestrator/scheduler.py` nennt zwei Zeiten:

- `0 7 * * *`: jeden Tag 07:00 UTC, eine kurze Recherche-Übung.
- `30 7 * * *`: jeden Tag 07:30 UTC, der Papiertest.

`create_scheduler` trägt sie ein und startet sie nicht. Das ist der Unterschied zu GitHub Actions: hier muss dein Rechner an sein und jemand muss den Scheduler starten. Für den Unterricht reicht es, den Plan zu lesen und von pytest prüfen zu lassen.

## Was n8n ist

n8n ist ein Programm, in dem du Abläufe aus Kästen baust. Jeder Kasten macht einen Schritt. Ein Pfeil gibt das Ergebnis an den nächsten Kasten. Du siehst den Ablauf, ohne ihn nur in Python zu lesen. Die Doku beginnt bei [n8n Docs](https://docs.n8n.io/).

**Cloud** heißt: n8n betreibt den Dienst für dich. Du richtest weniger ein und legst deine Abläufe auf deren Rechner. Das kostet nach deren Preisliste und du solltest lesen, wo die Daten liegen.

**Self-host** heißt: du startest n8n selbst, oft mit Docker. Die Daten bleiben in deiner Umgebung, und du kümmerst dich um Updates. Die Installationswege stehen unter [n8n selbst betreiben](https://docs.n8n.io/deploy/host-n8n) und konkret mit Docker unter [Installation mit Docker](https://docs.n8n.io/deploy/host-n8n/install-options/install-with-docker).

Für den Unterricht ist beides optional. Die Kommandozeile kann dieselbe Aufgabe.

## Den Agenten per Webhook anschließen

Ein Webhook ist eine Adresse, an die ein anderes Programm eine Nachricht schickt, um einen Lauf zu starten. Unser Empfänger steht in `orchestrator/webhook.py`. Er akzeptiert nur den Host `127.0.0.1`. Das ist die Adresse „dieser Rechner selbst“. Aus dem Internet ist er so nicht erreichbar.

In einem Terminal:

```bash
python -m orchestrator.main --serve
```

Du solltest lesen: `Webhook hört auf http://127.0.0.1:8787/run`.

In einem zweiten Terminal:

```bash
curl -s http://127.0.0.1:8787/run -H "Content-Type: application/json" -d "{\"agent\":\"content_draft\",\"task\":\"Schreibe einen Entwurf über mein Thema.\"}"
```

`curl` schickt die Anfrage. Die Antwort ist JSON mit `needs_human: true` und `published: false`. Beende den Webhook mit Strg+C.

Die Standardbibliothek, die diesen kleinen Server hergibt, ist [http.server](https://docs.python.org/3/library/http.server.html). Für einen öffentlichen Dienst ist sie nicht gedacht. Das ist hier auch nicht das Ziel.

## Ein Beispiel-Workflow

Die Datei `agent-system/examples/n8n/webhook-entwurf.json` hat drei Kästen:

1. **Manuell starten.** Du klickst. Nichts läuft nachts von allein.
2. **Agenten fragen.** Ein HTTP-Request, also ein Aufruf an `http://127.0.0.1:8787/run`, mit dem Entwurfs-Agenten. Der Knoten ist in der n8n-Doku der [HTTP Request](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.httprequest).
3. **Mensch liest den Entwurf.** Ein leerer Kasten. Er erinnert dich: hier endet die Automation. Du liest den Text. Es gibt keinen Kasten, der etwas in ein soziales Netzwerk stellt.

`active` steht auf falsch. Importiere die Datei in n8n über das Menü zum Import. Wenn eine n8n-Version ein Feld nicht mag, bleibt die Idee dieselbe: manuell starten, lokal fragen, selbst lesen. Ein Webhook-Kasten, falls du später den anderen Weg baust (n8n empfängt, statt zu senden), steht unter [Webhook-Node](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook). Auch dann gehört die Freigabe vor jede Veröffentlichung.
