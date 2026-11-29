# CR404 Nexus Academy

> **English:** CR404 Nexus Academy is a free, German-language learning workshop that shows beginners how to build a small AI multi-agent system on their own computer (orchestrator, router, three example agents, tests). Live site: https://cr404-nexus-academy.vercel.app · Clone: `git clone https://github.com/arondakoa/cr404-academy.git`

**Live:** [cr404-nexus-academy.vercel.app](https://cr404-nexus-academy.vercel.app) · **Links und Kanäle:** [cr404-nexus-academy.vercel.app/links](https://cr404-nexus-academy.vercel.app/links) · **Shop / Demo:** [cr-404.vercel.app](https://cr-404.vercel.app) · **GitHub:** [github.com/arondakoa](https://github.com/arondakoa)

## Klonen und lokal starten

```bash
git clone https://github.com/arondakoa/cr404-academy.git
cd cr404-academy
```

Lern-Website (Node.js 20 oder neuer):

```bash
cd web
npm install
npm run dev
```

Dann im Browser http://127.0.0.1:5173 öffnen.

Beispiel-Agenten (Python 3.10 oder neuer), siehe auch den Schnellstart unten:

```bash
cd agent-system
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m orchestrator.main --demo
```


Die CR404 Nexus Academy ist eine Lernwerkstatt für Einsteiger. Sie zeigt, wie du auf deinem eigenen Rechner ein kleines KI-Multi-Agenten-System für eine eigene Idee baust: eine Leitung (Orchestrator), eine Weiche (Router) und drei Beispiel-Agenten für Recherche, Entwurf und einen Papiertest.

Ein **Agent** ist ein Programm mit einer klaren Rolle. Ein **Orchestrator** ist die Leitung, die einen Auftrag an den passenden Agenten gibt. Texte bleiben Entwürfe, bis ein Mensch sie selbst veröffentlicht. Zahlen bleiben eine Übung auf dem Papier. Es geht kein Auftrag an eine Börse.

Die Kapitel stehen in `docs/` und als Website in `web/`. Das lauffähige Beispiel liegt in `agent-system/` und enthält Tests. Wer nur lesen will, kommt ohne Schlüssel aus. Wer später ein Modell anschließt, legt Schlüssel nur lokal in `agent-system/.env` ab. Diese Datei gehört nicht ins Git.

Dieses Repository ist öffentlich, damit du es klonen und nachbauen kannst. Die Live-Seite ist für Suchmaschinen freigegeben, weil im Vercel-Projekt `PUBLIC_INDEXING=true` gesetzt ist. Ohne diese Variable baut die Seite weiterhin mit `noindex`.

> Lernmaterial. Keine Anlageberatung, keine Steuerberatung, keine Rechtsberatung. Vergangene oder erfundene Zahlen sagen nichts über die Zukunft. Der Papiertest sendet keine echten Aufträge.

## Schnellstart

Python 3.10 oder neuer. Die geprüfte Fassung ist 3.12.

```bash
cd agent-system
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m orchestrator.main --demo
python -m pytest
```

Windows, im Ordner `agent-system`:

```powershell
py -3 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m orchestrator.main --demo
```

Die Lern-Website lokal ansehen:

```bash
cd web
npm install
npm run dev
```

Dieselben Kapitel stehen unter `docs/` zum Lesen auf GitHub. Die lange Installation für Windows, Mac und Linux steht in `docs/04-installation.md`.

Schlüssel, falls du später welche brauchst, kommen nur in `agent-system/.env`. Die Vorlage `agent-system/.env.example` enthält Platzhalter wie `you@example.com`, `mail.example.com` und `your-org/agent-system`.

## Was im Repository liegt

- `web/` ist die statische Lernseite mit Kapiteln.
- `docs/` sind dieselben Kapitel als Markdown.
- `agent-system/` ist das lauffähige Beispiel mit Tests.
- `LICENSE` ist PolyForm Shield 1.0.0. `TERMS.md` erklärt die Wahl auf Deutsch und bittet um eine rechtliche Prüfung. Eine Lizenz-Empfehlung steht unten.
- `.github/workflows/ci.yml` baut die Seite, führt die Tests aus und sucht nach Geheimnissen und persönlichen Daten.

## Social Media und Community

Die Links stehen in `web/src/config/social.ts`. Ein Eintrag erscheint auf der Startseite und im Footer nur, wenn `url` nicht leer ist. Eine leere `url` ist ein Platzhalter und wird nicht angezeigt.

Die Seite `/links` listet die öffentlichen Kanäle, die Academy, den Hub und den MSIT-Empfehlungslink. Hub und MSIT-Empfehlung sind dort als Werbung gekennzeichnet. Die Adressen stehen in `web/src/config/channels.js`.

Eingetragen sind der YouTube-Kanal von MSIT als Quelle, die Facebook-Gruppe, YouTube „Code rogue“, TikTok, Instagram, die WhatsApp-Gruppe, der CR404 Nexus Shop, die CR404 Nexus App, GitHub und LinkedIn. Eine leere `url` wird nicht angezeigt.

## Lizenz-Empfehlung

Verbindlich ist die Datei `LICENSE`, PolyForm Shield 1.0.0. Sie lässt Lernen, Ansehen, Ändern und eigene Systeme zu und nimmt ein konkurrierendes Angebot dieser Academy selbst aus, also zum Beispiel einen gehosteten Nachbau genau dieser Lernseite. `TERMS.md` ist die deutsche Lesehilfe und keine amtliche Übersetzung.

Für ein Repository, aus dem Menschen nur lernen und eigene Projekte bauen sollen, ist Shield passend, solange die Academy selbst nicht als fertiges Produkt weiterverkauft werden soll. Wer stattdessen eine möglichst bekannte, freizügige Lizenz will, lässt vor einem Austausch juristisch prüfen, ob MIT oder Apache-2.0 besser zu dem Ziel passt. Dieser Text ersetzt die `LICENSE` nicht.

## Suchmaschinen

Ohne Schalter baut die Seite mit `noindex`. Für die Live-Seite ist im Vercel-Projekt die Umgebungsvariable `PUBLIC_INDEXING=true` gesetzt.

```bash
cd web
PUBLIC_INDEXING=true npm run build
```

Dann wird das Robots-Meta-Tag zu `index, follow`, `robots.txt` erlaubt das Lesen und nennt die Sitemap (`web/public/sitemap.xml`). `web/middleware.js` setzt den HTTP-Header `X-Robots-Tag` nach derselben Regel. Titel, Beschreibung, Canonical-Link und Open-Graph-Tags stehen in `web/index.html`.

Wenn du die Academy für dich selbst nachbaust und veröffentlichst, ändere bitte Canonical-Link, `og:url`, `SITE_URL` in `web/indexing.mjs` und die Sitemap auf deine eigene Adresse.

## English

CR404 Nexus Academy shows beginners how to assemble a small multi-agent system for their own idea: an orchestrator, a router, three example agents, and a paper-trading exercise that never sends an order. Drafts are not published automatically. Secrets stay out of git. The repository is public so you can clone it. Search-engine indexing is switched on for the live site via `PUBLIC_INDEXING=true` in the Vercel project; without it, builds stay `noindex`. Read `TERMS.md` before reuse. The binding license is `LICENSE` (PolyForm Shield 1.0.0). A short suggestion about that choice is in the German section above.

## Credit

Projektinhaber: Justin. GitHub-Nutzername: arondakoa
