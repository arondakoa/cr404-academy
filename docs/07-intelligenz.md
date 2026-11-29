# Intelligenz reinbringen

Das Übungsmodell ist ein Platzhalter mit Absicht. Es zeigt die Form einer Antwort. Ein Sprachmodell, oft LLM genannt (large language model, großes Sprachmodell), formuliert freier. Es bekommt Text und gibt Text zurück. Es weiß nicht, was in deiner Straße gerade wahr ist. Du prüfst, was es behauptet.

## Eine API, in einem Satz

Eine API ist eine fest beschriebene Tür zu einem Programm. Du schickst eine Anfrage in einer vereinbarten Form und bekommst eine Antwort in einer vereinbarten Form. Die Tür von Anthropic beschreibt die [API-Übersicht](https://platform.claude.com/docs/en/api/overview). Die Nachrichtenform steht unter [Messages](https://platform.claude.com/docs/en/api/messages). Bei OpenAI fängt der Überblick beim [Text-Guide](https://developers.openai.com/api/docs/guides/text) an.

Im Code sind die Türen `AnthropicLLM` und `OpenAILLM` in `agents/llm.py`. Beide rufen nur dann ins Netz, wenn ein Schlüssel gesetzt ist und nicht mit `your-` beginnt. Sonst bekommst du eine deutsche Absage und es geht kein Request hinaus. Ein Request ist diese eine Anfrage.

So wechselst du, nachdem du in `.env` einen echten Schlüssel gesetzt hast:

```bash
# in .env, nur auf deinem Rechner
LLM_PROVIDER=anthropic
```

Dann noch einmal `--demo`. Lies die Antwort. Wenn sie eine Zahl oder eine Quelle nennt, prüfe sie woanders. Der Auftragstext in `prompts/research.txt` sagt dem Modell schon, dass es keine Zahlen erfinden soll. Modelle halten sich nicht immer daran.

`LLM_MAX_TOKENS=400` begrenzt, wie lang eine Antwort werden darf. Das ist der einfachste Schutz vor einer überraschenden Rechnung.

## Der System-Prompt

Der System-Prompt ist die Stellenbeschreibung. Er steht in `prompts/*.txt` und wird bei jedem Lauf vor die Aufgabe gesetzt. Schreib ihn wie eine gute Einarbeitung:

- Wer die Rolle ist.
- Welche Wörter sie erklären soll.
- Was sie nicht tun darf: nichts veröffentlichen, nichts kaufen, keine Anlageberatung, keine erfundenen Fakten.
- Wie die Antwort aussehen soll: kurz, auf Deutsch, warm.

Drei weitere Rollen zum Kopieren liegen in `examples/idea_prompts/`. Wie du sie anmeldest, steht bei [Eigene Ideen](09-eigene-ideen.md). Eine gute Einführung in das Formulieren gibt Anthropic unter [Prompt Engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview). OpenAI erklärt denselben Gedanken unter [Prompt engineering](https://developers.openai.com/api/docs/guides/prompt-engineering).

## Werkzeuge und Function Calling

Function Calling heißt: das Modell antwortet nicht nur mit einem Satz, sondern mit dem Wunsch, eine benannte Funktion aufzurufen, plus den Feldern dafür. Dein Programm führt die Funktion aus und gibt das Ergebnis zurück. Das Modell bekommt also keine freien Rechte an deinem Rechner. Es darf nur bitten. Du entscheidest, welche Bitten es gibt.

Im Recherche-Agenten sind das `save_note` und `search_notes`. Das Übungsmodell bittet um `save_note`, wenn die Aufgabe „merke“, „Notiz“ oder „speicher“ enthält. Die Schleife steht in `BaseAgent.complete_with_tools`. Die bezahlten Clients in diesem Startbeispiel holen bewusst nur Text. So bleibt der erste bezahlte Aufruf klein. Die Werkzeug-Runde übst du ohne Kosten am Übungsmodell. Die Form bei den Anbietern beschreiben [Anthropic Tool Use](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview) und [OpenAI Function Calling](https://developers.openai.com/api/docs/guides/function-calling).

## Gedächtnis und RAG

Ein Modell vergisst den letzten Lauf, sobald der Prozess endet. Gedächtnis musst du selbst hinlegen. Die kleinste Form hier ist `tools/notes.py`: eine JSON-Datei auf deinem Rechner.

RAG heißt Retrieval Augmented Generation. Auf Deutsch etwa: erst suchen, dann erzeugen. Du schneidest Texte in Stücke, suchst die Stücke, die zur Frage passen, und legst nur diese in den Auftrag. So muss das Modell nicht raten, was in deinen Unterlagen steht. `NotesStore.search` macht die Suche mit überlappenden Wörtern. Das ist absichtlich einfach. Eine Vektordatenbank ist ein späteres Werkzeug, das Stücke nach Bedeutung statt nach exakten Wörtern findet. Bau sie, wenn die Wortsuche zu wenig trifft und du weißt, welche Unterlagen du überhaupt besitzen darfst.

## Evals

Eine Evaluation, kurz Eval, ist eine feste Frage plus eine Regel, woran du eine brauchbare Antwort erkennst. In `evals/cases.json` stehen drei Fragen. Sie prüfen nicht, ob ein Modell die Welt richtig beschreibt. Sie prüfen die Form, die dich schützt: das Übungsmodell nennt sich selbst, der Entwurf bleibt ein Entwurf mit Freigabe, der Papiertest setzt `sent_to_exchange` auf falsch.

```bash
python -m evals.run_evals
```

Wenn du später ein echtes Modell anschließt, ergänze Fälle aus deiner Nische. Zum Beispiel: „der Entwurf enthält keine erfundene Öffnungszeit“ oder „der Text enthält das Wort Entwurf“. Halte die Fälle klein und wiederholbar. [pytest](https://docs.pytest.org/en/stable/getting-started.html) führt dieselben Gedanken als Tests aus.

## Kosten und Grenzen

Anbieter rechnen Tokens ab. Ein Token ist ungefähr ein Wortteil. Kurze Aufgaben und ein niedriges `LLM_MAX_TOKENS` halten die Übung klein. Schau ins Abrechnungsfenster des Anbieters, bevor du einen Zeitplan baust, der jede Stunde fragt. Ein Zeitplan vervielfacht jeden Aufruf.

Grenzen, die bleiben, auch mit einem teuren Modell:

- Es kann überzeugend falsch liegen.
- Es kennt deine Kunden nicht, wenn du sie ihm nicht gibst. Gib ihm keine Kundendaten, solange du nicht weißt, ob der Anbieter sie so verarbeiten darf.
- Es veröffentlicht nichts, weil unser Entwurfs-Agent `published` auf falsch setzt und den Text nur anzeigt. Ein Modell-Satz „ich habe das gepostet“ wäre eine Behauptung, keine Tat. Der Code postet nicht.
- Der Papiertest bleibt ein Heft, egal wie sicher der Text klingt.
