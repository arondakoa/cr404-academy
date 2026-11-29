# Glossar

Jedes Wort in einem Satz, den du auch einem Nachbarn erklären könntest.

## Agent

Ein Programm mit einer Rolle, einem Auftragstext und einem Ergebnis. Im Beispiel sind es Recherche, Entwurf und Papiertest.

## API

Eine fest beschriebene Tür zu einem Programm. Du schickst eine Anfrage in einer vereinbarten Form und bekommst eine Antwort zurück.

## Automation

Ein Schritt, der sich wiederholt, ohne dass du ihn jedes Mal tippst. Zum Beispiel ein Zeitplan oder ein Kasten in n8n.

## CI

Continuous Integration. Bei jedem neuen Stand laufen dieselben Prüfungen: Seite bauen, Tests, Suche nach Geheimnissen.

## Commit

Ein gespeicherter Stand in Git, mit einer Nachricht, was sich geändert hat.

## Container

Eine laufende Kopie eines Docker-Images. Das Image ist die Vorlage, der Container ist der Lauf.

## Cron

Eine Zeile mit fünf Zeitfeldern. Sie sagt, in welcher Minute, Stunde, an welchem Tag ein Job starten soll. Auf GitHub gilt sie in UTC.

## Docker

Ein Werkzeug, das ein Programm samt Umgebung in eine Vorlage packt, damit es auf einem anderen Rechner ähnlich startet.

## Entwurf

Ein Text, der noch nicht draußen ist. Im Beispiel bleibt er so lange ein Entwurf, bis du ihn selbst veröffentlichst.

## Eval

Eine feste Frage plus eine Regel, woran du eine brauchbare Antwort erkennst. Kurz für Evaluation.

## Fine-grained Token

Ein GitHub-Schlüssel, den du auf ein Repository und auf einzelne Rechte eingrenzt. Feingranular heißt: kleinteilig statt pauschal.

## Function Calling

Das Sprachmodell bittet um den Aufruf einer benannten Funktion. Dein Programm führt nur die Funktionen aus, die du erlaubt hast.

## Git

Das Programm, das die Geschichte deiner Dateien in Commits merkt.

## .gitignore

Eine Liste von Mustern, die Git nicht ins Repository legen soll. Bei uns zum Beispiel `.env`.

## HTTP

Das Protokoll, mit dem Browser und `curl` eine Anfrage an eine Adresse schicken. Ein Webhook in diesem Kurs ist so eine Anfrage.

## JSON

Ein Textformat für Listen und benannte Felder. Notizen, Beispielpreise und die Antwort des Webhooks sind JSON.

## LLM

Large Language Model, ein großes Sprachmodell. Es formuliert Text. Es ersetzt nicht deine Prüfung.

## Least Privilege

So wenig Erlaubnis wie möglich. Jede Schlüsselkarte öffnet nur die Tür, die sie wirklich braucht.

## MVP

Minimum Viable Product. Die kleinste Fassung, an der du den Kern noch erkennst.

## Multi-Agenten-System

Mehrere Agenten mit verschiedenen Rollen, plus eine Leitung, die Aufträge verteilt. Nicht jeder Schritt muss ein Agent sein. Manche Schritte sind einfache Funktionen.

## n8n

Ein Programm, in dem du Abläufe aus Kästen und Pfeilen baust.

## Orchestrator

Die Leitung. Sie nimmt die Aufgabe an und gibt sie an genau einen Agenten weiter.

## Paper Trading

Papiertest. Ein Handgriff wird aufgeschrieben, als ob er passieren würde, und dann nicht an eine Börse gesendet.

## PATH

Die Liste der Ordner, in denen das Terminal nach Programmen sucht. Fehlt ein Programm darin, sagt das Terminal „nicht gefunden“, obwohl es installiert ist.

## pip

Der Paketdienst von Python. Er installiert die Liste aus `requirements.txt` in deine virtuelle Umgebung.

## Platzhalter

Ein erkennbarer Ersatztext wie `you@example.com` oder `your-org/agent-system`. Er zeigt die Form, ohne ein echtes Geheimnis zu sein.

## Prompt

Der Auftragstext. Der System-Prompt ist die Stellenbeschreibung der Rolle. Deine Aufgabe ist der konkrete Satz dazu.

## pytest

Das Werkzeug, das die Testdateien ausführt und meldet, welche Behauptung nicht gehalten hat.

## RAG

Retrieval Augmented Generation. Erst passende Textstücke suchen, dann dem Modell nur diese Stücke geben. Die Wortsuche in den Notizen ist die kleine Übungsform.

## Repository

Der Projektordner samt Git-Geschichte. Auf GitHub liegt oft eine Kopie davon.

## Router

Die Weiche. Sie wählt den Agenten, entweder weil du den Namen gesagt hast oder weil ein Wort in der Aufgabe darauf hinweist.

## Scheduler

Der Wecker im Programm. Er ruft eine Funktion zu einer Uhrzeit auf, solange das Programm läuft.

## Secret

Ein geheimer Wert: Schlüssel, Passwort, Token. Er gehört in `.env` oder in die geheime Ablage, nicht in den Code.

## Token

Zwei Bedeutungen. Bei einem Sprachmodell: ein Textstück, das gezählt und abgerechnet wird. Bei GitHub: ein Schlüssel, mit dem sich ein Programm anmeldet.

## Tool

Ein Werkzeug: eine Funktion mit Namen und Feldern, die ein Agent aufrufen darf. Zum Beispiel eine Notiz speichern.

## UTC

Die Weltzeit ohne deine lokale Sommerzeit. Zeitpläne auf GitHub rechnen damit.

## venv

Die virtuelle Umgebung: ein Ordner `.venv` mit der Python-Installation nur für dieses Projekt.

## Webhook

Eine Adresse, an die ein anderes Programm eine Nachricht schickt, um einen Lauf zu starten. Unser Webhook hört nur auf dem eigenen Rechner.
