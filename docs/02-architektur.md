# Die Teile und wie sie sich etwas zuwerfen

Eine Aufgabe kommt bei dir rein. Sie läuft nicht durch fünfzehn Programme auf einmal. Sie läuft durch eine Leitung, eine Weiche und genau eine Fachkraft. Danach siehst du das Ergebnis auf dem Bildschirm.

```mermaid
flowchart TD
  Aufgabe[Deine Aufgabe] --> Leitung[Orchestrator]
  Wecker[Zeitplan] --> Leitung
  Leitung --> Weiche[Router]
  Weiche --> Recherche
  Weiche --> Entwurf
  Weiche --> Papiertest
  Recherche --> Notizen[Lokale Notizen]
  Entwurf --> Mensch[Du liest und entscheidest]
  Papiertest --> Heft[Lokales Heft]
  Recherche --> Anzeige[Anzeige, nichts wird gesendet]
  Entwurf --> Anzeige
  Papiertest --> Anzeige
  Check[Gesundheitscheck] -.prüft.-> Leitung
```

## Orchestrator, die Leitung

Der Orchestrator steht in `agent-system/orchestrator/service.py`. Er prüft, ob überhaupt eine Aufgabe da ist, fragt den Router und ruft dann genau einen Agenten auf. In das Ergebnis schreibt er zusätzlich, wen er gewählt hat. Das Feld heißt `routed_to`. So siehst du später in der Ausgabe, warum dieser Agent dran war.

## Router, die Weiche

Der Router steht in `orchestrator/router.py`. Du kannst den Agenten selbst nennen, zum Beispiel `paper_trader`. Wenn du keinen Namen nennst, schaut der Router auf Wörter in deinem Satz. „Papiertest“ geht zum Papier-Agenten. „Entwurf“ geht zum Entwurfs-Agenten. Alles andere geht zur Recherche. Unbekannte Namen bekommen eine klare Fehlermeldung mit der Liste der bekannten Agenten.

## Scheduler, der Wecker im Programm

Ein Scheduler ist ein Zeitplan, der eine Funktion aufruft, solange das Programm läuft. In `orchestrator/scheduler.py` stehen zwei Übungszeiten in UTC. UTC ist die Weltzeit, ohne deine Sommerzeit. Der Plan wird im Beispiel nicht von allein gestartet. Du siehst ihn, und die Tests prüfen, dass die zwei Wecker eingetragen sind. Mehr dazu unter [Automationen](08-automationen.md).

## Agenten, die Fachkräfte

Im Startbeispiel gibt es drei:

| Agent | Datei | Was er tut |
| --- | --- | --- |
| research | agents/research_agent.py | Erklärt und kann eine lokale Notiz speichern. |
| content_draft | agents/content_draft_agent.py | Schreibt einen Entwurf und setzt eine Freigabe. |
| paper_trader | agents/paper_trader.py | Rechnet mit Beispielzahlen und schreibt nur ins Heft. |

Alle drei erben von `BaseAgent` in `agents/base_agent.py`. Erben heißt: sie bekommen die gemeinsame Form und ändern nur ihren eigenen Teil. Die gemeinsame Form lädt den Auftragstext und kann Werkzeuge in einer kurzen Schleife aufrufen.

## Werkzeuge

Ein Werkzeug ist eine Funktion mit einem Namen und einem kleinen Formular. Der Recherche-Agent hat zwei: `save_note` und `search_notes`. Das Übungsmodell ruft `save_note` auf, wenn deine Aufgabe Wörter wie „merke“ oder „Notiz“ enthält. Danach kommt die Bestätigung zurück in den Text. Es gibt keine freie Erlaubnis, ins Internet zu schreiben oder Dateien außerhalb der Notiz anzufassen.

## Daten

Die Beispielpreise liegen fest in `fixtures/prices.json`. Darüber steht, dass es erfundene Unterrichtszahlen sind. Notizen landen in einer JSON-Datei, die Git nicht mitnimmt. JSON ist ein schlichtes Textformat für Listen und Felder. Ergebnisse eines Laufs kann das Programm nach `data/outputs/last_run.json` schreiben. Auch dieser Ordner bleibt lokal.

## Benachrichtigungen

Eine Benachrichtigung ist eine Nachricht an dich. `notifications/preview.py` baut zwei Dinge: einen Text fürs Terminal und eine E-Mail-Vorschau. In der Vorschau steht `sent: false`. Die Adressen sind Platzhalter (`you@example.com`, `mail.example.com`). Es wird keine Verbindung zu einem Postfach geöffnet.

## Debug

Debug heißt: du prüfst den Zustand, bevor du in einzelnen Zeilen suchst. `python -m debug.health_check` schaut, ob Python neu genug ist, ob der Papiertest an ist, ob die Auftragstexte da sind und ob `.env` in der Ignore-Datei steht. Eine Ignore-Datei sagt Git, welche Dateien es nicht ins Repository legen soll.

## Wie die Agenten zusammenarbeiten

Sie rufen sich in diesem Startbeispiel nicht gegenseitig auf. Das ist Absicht. Du siehst eine Übergabe: du, Leitung, eine Fachkraft, Ergebnis. Wenn du später eine zweite Übergabe willst, kann der Orchestrator das Ergebnis der Recherche als Text an den Entwurf geben. Bau das erst, wenn die eine Übergabe langweilig geworden ist.

Eine größere Landkarte, falls du später Rollen ergänzen willst:

1. Recherche zu einem Thema.
2. Ein ehrlicher Ideen-Check mit offenen Fragen, ohne Noten, die Geld versprechen.
3. Marktbeobachtung nur als Papiertest.
4. Ein Themen-Monitor, der Nachrichten sammelt und nichts kauft.
5. Ein Lern-Heft für Aufteilungen, wieder nur auf dem Papier.
6. Eine Notiz zu möglichen Zusammenhängen, mit dem Satz „das ist eine Vermutung“.
7. Eine Sammlung eigener Angebotsideen, ohne Einkommenszahlen.
8. Ein kurzer Tagesüberblick aus den lokalen Ergebnissen.
9. Pflege der Auftragstexte.
10. Ein Fehler-Wächter, der Tests startet.
11. Ein Inhaltsplan, der Entwürfe sammelt.
12. Ein Entwurf-Helfer, der nie selbst veröffentlicht.
13. Ein Quellen-Sammler, der nur Seiten liest, die das erlauben, und nichts hinter einer Anmeldung wegkopiert.
14. Ein Rechen-Helfer für Durchschnitte und ähnliche Übungen.
15. Ein Protokoll, das festhält, was das System getan hat.

Davon sind im Ordner drei wirklich programmiert: Recherche, Entwurf, Papiertest. Der Rest ist eine Speisekarte, keine laufende Maschine.

## Der Ordner

```text
agent-system/
  orchestrator/     Leitung, Weiche, Zeitplan, Webhook, Start
  agents/           Basisklasse und drei Fachkräfte
  tools/            Notizen, Beispielpreise, Papiertest-Sperre
  prompts/          Auftragstexte als eigene Dateien
  notifications/    Anzeige und E-Mail-Vorschau
  fixtures/         feste Unterrichtszahlen
  evals/            kleine Prüfaufgaben
  debug/            Gesundheitscheck
  examples/         Zeitplan, n8n, Ideen-Texte
  tests/            pytest
  .env.example      Platzhalter, keine echten Schlüssel
```
