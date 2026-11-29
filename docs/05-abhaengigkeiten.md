# Abhängigkeiten und Umgebungen

Eine Abhängigkeit ist ein Paket, ohne das dein Programm einen Teil seiner Arbeit nicht tut. Die Liste steht in `agent-system/requirements.txt`. pip installiert genau diese Versionen, damit dein Rechner und der Test auf GitHub dasselbe sehen.

## Paket für Paket

**python-dotenv.** Dein Programm liest Einstellungen aus der Umgebung. Die Umgebung ist eine Liste von Namen und Werten, die das Terminal dem Programm mitgibt. Die Datei `.env` ist eine bequeme Art, diese Liste auf deinem Rechner zu halten. python-dotenv liest sie beim Start. Der Code steht in `config.py`. Schon gesetzte Werte überschreibt er nicht. So gewinnen die Tests, wenn sie absichtlich `TRADING_MODE=paper` setzen.

**APScheduler.** Das ist der Wecker im Programm. Er kann eine Funktion zu einer Uhrzeit aufrufen, solange der Prozess läuft. Ein Prozess ist ein laufendes Programm. Im Beispiel wird der Wecker angelegt und von den Tests geprüft. Er tickt nicht von allein, wenn du `--demo` startest.

**tzlocal.** APScheduler will wissen, welche Zeitzone der Rechner hat. tzlocal beantwortet das. Im Plan des Beispiels steht trotzdem fest `UTC`, damit Sommerzeit dich nicht überrascht.

**pytest.** pytest sucht Dateien namens `test_*.py`, ruft die Funktionen darin auf und sagt dir, welche Annahme nicht gehalten hat. Es gehört zum Lernen dazu, nicht in einen späteren Verkauf. Die kleinen Helfer, die pytest und APScheduler selbst mitbringen, musst du am ersten Tag nicht einzeln kennen. pip holt sie mit.

Die Form der Liste erklärt pip hier: [requirements-Datei](https://pip.pypa.io/en/stable/reference/requirements-file-format/).

## Die Datei .env, und warum sie nie auf GitHub liegt

Schlüssel sind Geheimnisse. Ein Geheimnis in einem Repository ist wie ein Haustürschlüssel, den du in ein Schaufenster legst. Auch ein privates Repository ist der falsche Ort: Menschen und Automationen bekommen ihn zu lesen, und die Geschichte merkt sich alte Stände.

Deshalb gibt es zwei Dateien:

- `.env.example` enthält nur Platzhalter wie `your-anthropic-api-key`, `you@example.com`, `mail.example.com` und `your-org/agent-system`. Die darf ins Repository.
- `.env` ist deine Kopie mit echten Werten, falls du später welche hast. Sie steht in `.gitignore`. Git ignoriert sie. Die Prüfungen im Test und der Gesundheitscheck schauen, dass das so bleibt.

Anlegen, im Ordner `agent-system`:

```bash
cp .env.example .env
```

Unter Windows PowerShell: `Copy-Item .env.example .env`

Für den ersten Lauf musst du nichts eintragen. `LLM_PROVIDER=stub` und `TRADING_MODE=paper` reichen.

Was die Zeilen bedeuten:

| Name | Bedeutung im Beispiel |
| --- | --- |
| APP_ENV | development ist dein Lernrechner. production wäre ein dauerhaft laufender Server. Den baust du hier nicht. |
| LLM_PROVIDER | stub, anthropic oder openai. Am Anfang stub. |
| LLM_MAX_TOKENS | Obergrenze für eine spätere bezahlte Antwort. Ein Token ist ein Textstück, das der Anbieter zählt und abrechnet. |
| ANTHROPIC_API_KEY | Platzhalter, bis du bewusst einen Schlüssel einträgst. |
| OPENAI_API_KEY | derselbe Gedanke für den anderen Anbieter. |
| TRADING_MODE | muss paper sein. Andere Werte wirft der Papiertest weg. |
| MAIL_USER, SMTP_HOST | Platzhalter you@example.com und mail.example.com. Es wird keine Post gesendet. |
| GITHUB_TOKEN | später ein feingranularer Token, erklärt unter Sicherheit. |
| GITHUB_REPO | dein Repository in der Form your-org/agent-system. |
| EXCHANGE_API_KEY | falls du irgendwann Kurse nur lesen willst. Dieses Beispiel liest den Wert nicht. |
| TELEGRAM_BOT_TOKEN | Platzhalter für einen späteren Hinweis. Es wird nichts gesendet. |

## Entwicklung und späterer Betrieb

**Entwicklung** ist der Zustand auf deinem Rechner: Übungsmodell, Papiertest, Ausgaben nur bei dir, Fehlermeldungen sichtbar. `APP_ENV=development` beschreibt genau das.

**Production** wäre ein Dienst, der auch läuft, wenn du den Deckel vom Laptop zuklapst, und den andere Leute erreichen. Dafür brauchst du getrennte Schlüssel, eine eigene `.env` auf jenem Rechner, und immer noch `TRADING_MODE=paper`, bis du selbst eine ganz andere Software geschrieben und geprüft hast. Dieses Repository richtet keinen solchen Betrieb ein und deployt nichts. Deployen heißt: die Seite oder das Programm auf einen Server legen, damit es unter einer Adresse erreichbar ist.

Die Datei `vercel.json` im Repository beschreibt nur, wie die Lern-Website später als statische Dateien gebaut werden könnte. Statisch heißt: der Browser bekommt fertiges HTML, CSS und JavaScript, ohne dass für jeden Klick ein Agent läuft. Es ist kein Auftrag, jetzt etwas zu veröffentlichen.
