# Dein erster Agent

Du startest jetzt die Werkstatt. Sie benutzt das Übungsmodell. Ein echtes Sprachmodell kommt erst im nächsten Kapitel, und auch dort nur, wenn du es willst.

Geh in den Ordner `agent-system`. Die virtuelle Umgebung ist aktiv. Vor der Zeile steht `(.venv)`. Wenn nicht, hole das aus [Installation](04-installation.md) nach.

```bash
python -m orchestrator.main --demo
```

`python -m orchestrator.main` startet die Datei `orchestrator/main.py` als Modul. `--demo` sagt: spiel drei Aufgaben durch.

## Was du sehen sollst

Drei Blöcke.

1. **research.** Der Text beginnt mit „Übungsmodell“. Das ist ehrlich: es wurde kein Anbieter angerufen. Die Aufgabe steht noch einmal im Satz, damit du siehst, dass sie angekommen ist.
2. **content_draft.** Die erste Zeile sagt „FREIGABE NÖTIG. Nichts wurde veröffentlicht.“ Die Kurzfassung beginnt mit „ENTWURF“.
3. **paper_trader.** Du siehst „Papiertest DEMO-COIN“ und „nichts gesendet“. Darunter stehen zwei Durchschnitte aus den erfundenen Zahlen in `fixtures/prices.json`. Die letzten drei Werte sind 103, 104 und 106. Ihr Durchschnitt ist 104,33. Die letzten fünf ergeben 102,8. Weil der kurze Durchschnitt höher liegt, stünde im Heft ein simulierter Kauf mit Menge 1. `sent_to_exchange` bleibt falsch. Es gibt im Code keinen Aufruf einer Börse.

Zusätzlich schreibt das Programm `data/outputs/last_run.json`. Diese Datei ist für dich lokal. Git nimmt sie nicht mit.

## Die Basisklasse, in Ruhe gelesen

Öffne `agents/base_agent.py`.

`AgentResult` ist die Form jeder Antwort: welcher Agent, eine kurze Zeile, ein längerer Text, ein Datenfeld und ein Ja oder Nein bei `needs_human`. `to_dict` macht daraus JSON, damit der Webhook und die Datei dieselbe Form haben.

`load_prompt` liest eine Textdatei aus `prompts/`. Der Auftragstext liegt absichtlich nicht mitten im Python-Code. Du kannst die Rolle ändern, ohne die Steuerung anzufassen.

`complete_with_tools` ist die Schleife. Sie schickt die Aufgabe ans Sprachmodell. Wenn das Modell ein Werkzeug nennen will, führt der Agent es aus und gibt das Ergebnis zurück. Nach höchstens vier Runden hört sie auf. So kann ein Fehler nicht endlos kreisen. Das Übungsmodell nutzt genau eine Runde für eine Notiz und antwortet dann mit Text.

## Der Recherche-Agent

Öffne `agents/research_agent.py`. Er setzt `name` und `prompt_name`. Er besitzt ein `NotesStore`. Das ist die JSON-Datei mit deinen Notizen. Zwei Werkzeuge sind erlaubt: speichern und suchen. Alles andere bekommt die Antwort „unbekanntes Werkzeug“.

Probier die Notiz:

```bash
python -m orchestrator.main --agent research --task "Merke dir: Meine Nische ist ein Reparaturservice am Samstag."
```

Du solltest lesen, dass die Notiz auf diesem Rechner liegt. Die Datei entsteht unter dem Pfad aus `NOTES_PATH` oder, wenn du nichts setzt, unter `data/notes.json`. Auch die ignoriert Git.

## Der Entwurf und der Papiertest allein

```bash
python -m orchestrator.main --agent content_draft --task "Schreibe einen Entwurf für einen Aushang."
python -m orchestrator.main --agent paper_trader --task "Papiertest mit den Beispieldaten."
```

Wenn du den Namen weglässt, entscheidet der Router über Wörter. „Entwurf“ und „Papiertest“ kennst du schon aus der [Architektur](02-architektur.md).

## Der Gesundheitscheck und die Tests

```bash
python -m debug.health_check
python -m pytest
```

Der Check sagt „in Ordnung“, wenn Python, Papiertest, Auftragstexte und die Ignore-Regel stimmen. pytest sagt am Ende, wie viele Tests bestanden sind. Ein Test ist eine kleine, wiederholbare Behauptung, zum Beispiel: „im Papiertest ist sent_to_exchange falsch“.

## Wenn etwas anderes kommt

Eine leere Aufgabe endet mit dem Satz, dass du einen Satz schreiben sollst. Ein unbekannter Agent nennt die drei bekannten Namen. `TRADING_MODE` auf etwas anderem als `paper` endet mit einer PermissionError, also einer Absage aus der Sicherheitsregel. Mehr Fälle stehen in der [Fehlerhilfe](12-fehlerhilfe.md).
