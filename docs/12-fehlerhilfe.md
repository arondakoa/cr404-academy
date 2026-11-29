# Fehlerhilfe und FAQ

Lies die erste Zeile der Meldung. Sie nennt oft die Datei oder den fehlenden Befehl. Danach erst die lange Spur darunter. Eine Spur ist die Liste der Funktionen, die gerade ineinander steckten.

## Häufige Meldungen

**`python` oder `python3` wurde nicht gefunden.** Der Interpreter ist nicht installiert oder nicht im PATH. Hol die Installation nach und öffne das Terminal neu. Unter Windows nimm `py -3 --version`.

**`No module named pip` oder `No module named orchestrator`.** Du stehst im falschen Ordner oder die Umgebung ist nicht aktiv. `cd` nach `agent-system`. Dort `source .venv/bin/activate` beziehungsweise unter Windows den Activate-Befehl. Dann `python -m pip install -r requirements.txt`.

**PowerShell will `Activate.ps1` nicht ausführen.** Setze für dieses eine Fenster `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned` und aktiviere noch einmal. Die Erklärung steht in der [Installation](04-installation.md).

**`PermissionError` und der Text zum Papiertest.** `TRADING_MODE` ist nicht `paper`. Setze ihn in `.env` zurück oder lösche die Zeile. Der Standard ohne Zeile ist bereits paper.

**`Unbekannter Agent`.** Die Namen sind `research`, `content_draft` und `paper_trader`. Der Router nennt sie in der Meldung.

**`Die Aufgabe ist leer`.** `--task` braucht einen Satz in Anführungszeichen. Ohne Anführungszeichen zerschneidet das Terminal den Satz an den Leerzeichen.

**`System-Prompt fehlt`.** Die Datei unter `prompts/` heißt anders als `prompt_name` in der Klasse. Beide Namen müssen gleich sein, ohne `.txt` im Python-Namen.

**pytest ist rot.** Lies die Zeile `E` unter dem Testnamen. Sie sagt, welcher Vergleich nicht stimmte. Starte einen einzelnen Test so:

```bash
python -m pytest tests/test_system.py::test_paper_math_and_refusal
```

**Der Webhook antwortet nicht.** Läuft `--serve` im anderen Fenster? Ist die Adresse genau `http://127.0.0.1:8787/run`? Ein Aufruf von `0.0.0.0` wird abgelehnt. Das ist Absicht.

**`claude` wurde nicht gefunden.** Die Setup-Seite von Claude Code hat den Abschnitt zum PATH. Terminal neu öffnen. Kopiere den Installationsbefehl neu von [code.claude.com/docs/en/setup](https://code.claude.com/docs/en/setup), wenn die Version sich geändert hat.

**Docker sagt command not found.** Docker Desktop ist nicht gestartet, oder die Linux-Gruppe `docker` fehlt. Der erste Agent braucht Docker nicht.

**Die Lern-Website ist weiß oder leer.** Im Ordner `web` einmal `npm install` und `npm run dev`. Die Adresse zeigt das Terminal, meist `http://127.0.0.1:5173`.

## Kurze Fragen

**Muss ich bezahlen, um die Demo zu sehen?** Nein. Das Übungsmodell und die Beispielzahlen brauchen kein Konto.

**Darf der Agent schon posten, wenn ich ja sage?** In diesem Code gibt es keinen Post-Schritt. Ja sagen heißt: du nimmst den Text und veröffentlichst ihn selbst, an dem Ort, den du meinst.

**Kann ich die Beispielzahlen durch echte Kurse ersetzen?** Du kannst die Datei `fixtures/prices.json` für eine Übung mit anderen Zahlen füllen. Ein Abruf einer Börse und ein Auftrag sind damit nicht eingebaut und sollen es in dieser Fassung nicht werden.

**Warum UTC und nicht meine Uhr?** Damit Sommer- und Winterzeit den Plan nicht verschieben. 07:30 UTC ist je nach Ort eine andere Lokalzeit. Rechne sie um, bevor du einen Cron kopierst.

**Wo ist der Knopf für fünfzehn Agenten?** Den gibt es nicht. Drei Agenten sind programmiert. Die anderen Rollen sind eine Liste zum Selberbauen, eine nach der anderen.

**Die Seite sagt, sie sei privat.** Das stimmt, bis der Projektinhaber ausdrücklich veröffentlicht. Ein `vercel.json` ist nur die Bauanleitung für später. Es hat niemand etwas deployt, nur weil die Datei existiert.
