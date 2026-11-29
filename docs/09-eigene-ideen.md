# Eigene Ideen umsetzen

Das Beispiel ist eine Bäckerei nur als Bild. Deine Nische ist der Ort, an dem du dich auskennst: ein Reparaturdienst, ein Chor, ein Laden, ein Kurs, eine Beratung. Die Agenten werden nützlich, wenn ihre Auftragstexte deine Wörter benutzen und deine Grenzen kennen.

## Drei Vorlagen

In `agent-system/examples/idea_prompts/` liegen drei kurze Stellenbeschreibungen.

- `lokales_angebot.txt` für einen Aushang oder eine Leistungsbeschreibung. Erfundene Öffnungszeiten und Preise sind verboten. Der Text bleibt ein Entwurf.
- `lern_newsletter.txt` für einen Lernbrief. Jede Zahl, die du noch prüfen musst, steht in eckigen Klammern. Es wird nichts versendet.
- `recherche_schreibtisch.txt` für einen Stapel offener Fragen und den nächsten menschlichen Schritt. Das Modell darf nicht behaupten, es hätte eine Seite besucht.

Lies eine Datei laut. Streich, was nicht zu dir passt. Ergänze drei Dinge, die in deiner Nische besonders oft falsch wären. Bei einem Laden sind das Preise und Lagerbestand. Bei einem Chor sind das Termine. Bei einer Beratung ist das der Eindruck, es handle sich um Rechts- oder Medizinrat.

## Einen Agenten an deine Idee hängen

1. Kopiere `prompts/research.txt` nach `prompts/mein_thema.txt` und schreibe die Rolle um. Oder nimm eine der Vorlagen und lege sie unter `prompts/` ab.
2. Kopiere `agents/research_agent.py` nach `agents/mein_thema.py`. Ändere `name` und `prompt_name` auf `mein_thema`. Lass die Werkzeuge weg, wenn die Rolle nur schreiben soll. Dafür kannst du dich näher an `content_draft_agent.py` halten und `needs_human` auf wahr lassen, sobald ein Text nach draußen könnte.
3. Öffne `orchestrator/registry.py`. Importiere die neue Klasse und setze eine Zeile in `default_agents`. Der Schlüssel, zum Beispiel `mein_thema`, ist der Name, den du `--agent` geben kannst.
4. Ergänze in `orchestrator/router.py` ein klares Wort, das zu dieser Rolle führt. Nimm ein Wort, das nicht in jedem Satz steckt.
5. Starte `python -m orchestrator.main --agent mein_thema --task "Dein Satz"`.
6. Schreibe in `tests/` eine Funktion, die genau eine Grenze prüft. Zum Beispiel: der Entwurf setzt `published` auf falsch.

Mehr als eine neue Rolle an einem Abend wird unübersichtlich. Die Leitung, die Weiche und die Freigabe sind das Muster. Die fünfzehn Namen in der [Architektur](02-architektur.md) sind eine Speisekarte, keine Pflicht.

## Sätze, mit denen du eine Rolle entwirfst

Schreib diese Sätze auf Papier, bevor du sie in eine Prompt-Datei setzt.

- Für wen ist das Ergebnis, und was soll die Person danach tun können?
- Welche drei Fehler wären in dieser Nische peinlich oder teuer?
- Welche Tatsachen darf das Modell nie erfinden?
- Wo muss ein Mensch ja sagen, bevor etwas den Rechner verlässt?
- Welche Daten bleiben lokal, weil sie anderen Menschen gehören?

Ein brauchbarer Auftrag an den Entwurf klingt dann so: „Schreibe einen Entwurf für einen Samstags-Aushang meines Reparaturservice. Lass Preise und Uhrzeiten als Lücken. Sag am Ende, dass ich den Text selbst aufhängen muss.“

## Die Grenze zum Weitergeben

Du darfst das Gelernte für dein eigenes System und deine eigene Idee nutzen. Dieses Academy-Projekt selbst, oder eine im Wesentlichen gleiche Kopie, als gehosteten Dienst anzubieten oder weiterzuverkaufen, ist ohne Erlaubnis nicht vorgesehen. Die juristische Form steht in [Rechtliches](15-rechtliches.md). Eine Anwältin oder ein Anwalt sollte prüfen, ob dein konkretes Angebot noch „dein System“ oder schon „diese Plattform als Produkt“ ist. Die Linie ist im Einzelfall nicht immer offensichtlich.
