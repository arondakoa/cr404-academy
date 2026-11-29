# Was wichtig ist, und was du am Anfang weglassen kannst

Ein MVP ist ein Minimum Viable Product, also die kleinste Fassung, an der du den Kern noch erkennen kannst. Hier ist der Kern: eine Aufgabe kommt rein, eine Fachkraft antwortet, du siehst das Ergebnis, und nichts verlässt den Rechner ungefragt.

## Der Weg für die erste Woche

1. Python, virtuelle Umgebung, pip. Node nur, wenn du die Lern-Website lokal ansehen willst.
2. `python -m orchestrator.main --demo` und die drei Ausgaben laut lesen.
3. Eine eigene Notiz mit „Merke dir“ speichern und die JSON-Datei öffnen.
4. `python -m pytest` und den Gesundheitscheck laufen lassen.
5. Einen Auftragstext in deinen Worten umschreiben und noch einmal starten.

Damit hast du das Muster. Alles andere ist Ausbau.

## Danach, wenn das Muster sitzt

- Ein echter Anbieter, mit niedrigem Token-Limit und einem Blick ins Abrechnungsfenster. Siehe [Intelligenz](07-intelligenz.md).
- Eine E-Mail-Vorschau, die du selbst in dein Postfach kopierst. Der automatische Versand bleibt aus, bis du weißt, wohin die Post geht und wer sie lesen darf.
- Ein Agent für deine Nische, plus ein Test für seine wichtigste Grenze.
- Der Webhook auf `127.0.0.1`, wenn du den Ablauf in n8n sehen willst.

## Später, und nur mit einem Grund

- Ein Cron auf GitHub, immer noch mit Übungsmodell oder mit einem bewussten, kleinen Modell-Aufruf.
- Docker, wenn du die Demo auf einem zweiten Rechner gleich aussehen lassen willst.
- Eine Wortsuche über eigene Unterlagen, und erst danach eine Vektordatenbank.
- Weitere Rollen aus der Speisekarte in der Architektur.

## Was du am Anfang weglassen kannst

- Fünfzehn Agenten auf einmal. Drei reichen, um die Übergabe zu verstehen.
- Jeden bezahlten Datendienst. Die Beispielzahlen liegen in einer Datei.
- Einen Börsen-Schlüssel. Lesen und Handeln sind verschiedene Rechte, und dieses Beispiel tut keines von beiden über das Netz.
- Automatisches Veröffentlichen, automatisches Verschicken, automatisches Bestellen.
- Einen gemieteten Server und eine öffentliche Adresse.
- Diese Lern-Website irgendwohin zu deployen. Sie ist vorbereitet, aber privat. Veröffentlichen ist ein eigener, bewusster Schritt des Projektinhabers.

Wenn du später etwas von dieser Liste doch baust, schreibe zuerst den Test, der die Grenze festhält. Der Papiertest hat das schon: `TRADING_MODE` darf nur `paper` sein, und `sent_to_exchange` ist falsch.
