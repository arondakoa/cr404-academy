# Sicherheit

Sicherheit heißt hier: Geheimnisse bleiben geheim, jedes Programm darf nur das, was es für die Übung braucht, und nichts mit echtem Geld oder einer Öffentlichkeit passiert aus Versehen.

## Geheimnisse und die Datei .env

Ein Secret ist ein Wert, den andere nicht kennen sollen: ein API-Schlüssel, ein Passwort, ein Token. Er steht in `.env` oder in der geheimen Ablage von GitHub Actions. Er steht nicht im Python-Code, nicht in einem Screenshot und nicht in einem Commit.

`.gitignore` nennt `.env`. Der Gesundheitscheck und ein Test schauen darauf. Bevor du etwas hochlädst, schau selbst:

```bash
git status
```

Wenn `.env` in der Liste auftaucht, brich ab und prüfe die Ignore-Datei. Die offizielle Erklärung der Ignore-Datei ist [gitignore](https://git-scm.com/docs/gitignore).

Dieses Repository lässt in der CI zusätzlich zwei Suchen laufen. CI heißt Continuous Integration: bei jedem Stand werden dieselben Prüfungen automatisch ausgeführt. Eine Suche ist gitleaks, ein Werkzeug, das nach typischen Schlüsselformen schaut: [gitleaks](https://github.com/gitleaks/gitleaks). Die andere ist `scripts/scan_personal_data.py`. Sie bricht ab, wenn persönliche Muster aus der alten Vorlage auftauchen, und sie erlaubt den GitHub-Namen des Projektinhabers nur im Credit des README.

## Least Privilege

Least Privilege heißt: so wenig Erlaubnis wie möglich. Eine Erlaubnis ist das Recht, eine bestimmte Tür zu öffnen. Eine Schlüsselkarte für eine Tür ist besser als ein Generalschlüssel.

**GitHub.** Lege einen Fine-grained Personal Access Token an, also einen feingranularen Token. Der Weg steht in der [Token-Doku von GitHub](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens). Stell ihn so ein:

- Nur dein Konto als Besitzer der Ressource.
- Nur das eine Repository, zum Beispiel in der Form your-org/agent-system.
- Contents: Read, solange nichts automatisch committet werden muss. Write erst, wenn du genau diesen einen Schreibvorgang willst und den Ablauf kennst.
- Ein Ablaufdatum in 30 oder 90 Tagen.
- Keine Rechte für Administration, Secrets oder Workflows, solange du sie nicht für einen benannten Schritt brauchst.

Der aktive Workflow dieses Repos bittet GitHub nur um `contents: read`. Das ist dasselbe Prinzip.

**Börse oder Kurs-Schnittstelle.** Wenn du irgendwann einen Schlüssel anlegst, schalte nur das Lesen ein. Schalte Handel und Auszahlung aus. Trag, falls die Börse das anbietet, nur die eine Adresse ein, von der du liest. Dieses Beispiel liest solche Schlüssel nicht und hat keine Funktion, die einen Auftrag sendet. `TRADING_MODE` muss `paper` bleiben. Die Sperre steht in `tools/safety.py` und wird vor dem Heft-Eintrag aufgerufen.

**Modell-Schlüssel.** Er darf Text anfordern. Er muss nicht deine GitHub-Rechte und nicht dein Postfach besitzen. Jeder Dienst bekommt einen eigenen Schlüssel, damit du einen davon wegwerfen kannst, ohne die anderen zu öffnen.

## Der Mensch bleibt in der Schleife

Der Entwurfs-Agent setzt `needs_human` und `published: false`. Die Konsole sagt „FREIGABE NÖTIG“. Die n8n-Vorlage endet bei „Mensch liest den Entwurf“. Es gibt keinen Schritt, der einen Text selbst in ein Netzwerk stellt.

Das ist eine Produktentscheidung, keine Bequemlichkeit. Automatisch veröffentlichte Entwürfe können falsche Preise, falsche Versprechen oder die Worte eines Modells enthalten, die du so nicht sagen würdest. Du liest, du änderst, du veröffentlichst selbst.

Dieselbe Tür gilt für Post. `email_preview` baut einen Brief an `you@example.com` über `mail.example.com` und setzt `sent` auf falsch. Versand baust du erst, wenn du den Text gesehen hast und ein eigenes Postfach bewusst anschließt.

## Papiertest

Paper Trading bedeutet: die Zahlen und der mögliche Handgriff werden aufgeschrieben, als ob, und dann nicht ausgeführt. Die Beispielreihe DEMO-COIN ist erfunden. Der letzte Preis ist eine Unterrichtszahl. Zwei Durchschnitte sind eine Rechenübung, keine Einschätzung, ob etwas steigen oder fallen wird.

> **Hinweis.** Keine Anlageberatung. Vergangene und erfundene Zahlen sagen nichts über die Zukunft. Es werden keine echten Aufträge erzeugt.

Wenn du später öffentliche Kursdaten lesen willst, ist eine Quelle ohne Schlüssel zum Üben die Doku von [CoinGecko](https://docs.coingecko.com/). Auch dann bleibt der Schritt „lesen“ getrennt vom Schritt „beauftragen“. Diesen zweiten Schritt enthält das Beispiel nicht.
