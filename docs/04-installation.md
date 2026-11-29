# Installation, Schritt für Schritt

Du installierst Werkzeuge. Ein Werkzeug ist hier ein Programm auf deinem Rechner. Die Reihenfolge unten ist die ruhige: erst das Terminal verstehen, dann Python, dann die virtuelle Umgebung, dann pip, dann dieses Beispiel. Node, Git, Docker, der Editor und Claude Code kommen danach. Docker und Claude Code darfst du überspringen, bis du sie wirklich brauchst.

Prüfe nach jedem Schritt, ob der Befehl eine Versionsnummer zeigt. Eine Versionsnummer sagt dir, welches Ausgabe-Datum des Programms installiert ist.

## Das Terminal öffnen

**Was es ist.** Ein Textfenster für Befehle.

**Warum.** Installation, Start und Tests laufen über Befehle. Du siehst genau, was der Rechner tut.

**Windows.** Installiere das Windows-Terminal von Microsoft, falls es noch fehlt: [Windows-Terminal](https://learn.microsoft.com/en-us/windows/terminal/). Öffne es. Eine Zeile, die mit `PS` beginnt, ist PowerShell. Eine Zeile, die nur mit `C:\` beginnt, ist die Eingabeaufforderung. Die Befehle unten sagen dazu, welche von beiden gemeint ist.

**Mac.** Öffne Spotlight mit `Befehl` und `Leertaste`, tippe `Terminal` und starte das Programm.

**Linux.** Suche im Menü nach „Terminal“ oder drücke `Strg+Alt+T` auf Ubuntu.

**Prüfen.** Du siehst eine Zeile mit einem blinkenden Cursor und kannst tippen.

**Typische Fehler.** Du tippst Befehle in ein Suchfeld oder in ein Dokument. Sie müssen in diesem Fenster stehen. Unter Windows verwechselt PowerShell `&&` manchmal. Setze dann jeden Befehl in eine eigene Zeile.

## Python

**Was es ist.** Python ist die Programmiersprache, in der die Agenten geschrieben sind. Die Sprache ist der Wortschatz. Der Python-Interpreter ist das Programm, das diese Wörter ausführt.

**Warum.** Der Orchestrator, die Agenten und die Tests sind Python. Ohne Interpreter passiert nichts.

**Windows.** Öffne [python.org/downloads/windows](https://www.python.org/downloads/windows/) und lade das aktuelle Python 3. Auf der ersten Seite des Installers setzt du den Haken bei „Add python.exe to PATH“. PATH ist die Liste der Orte, an denen Windows nach Programmen sucht. Ohne den Haken findet das Terminal Python nicht. Klicke dann auf „Install Now“.

**Mac.** Öffne [python.org/downloads/macos](https://www.python.org/downloads/macos/) und installiere das aktuelle Python 3. Das alte `python`, das manchmal schon auf dem System liegt, ist nicht das, was du willst. Nutze danach `python3`.

**Linux, Ubuntu oder Debian.**

```bash
sudo apt update
sudo apt install python3 python3-venv python3-pip
```

`sudo` führt den Befehl mit Verwaltungsrechten aus. `apt` ist der Paketdienst dieser Linux-Variante. Ein Paketdienst installiert Programme aus einer geprüften Sammlung.

**Linux, Fedora.**

```bash
sudo dnf install python3 python3-pip
```

**Prüfen.**

```bash
python3 --version
```

Unter Windows, wenn `python3` unbekannt ist:

```powershell
py -3 --version
```

Du willst 3.10 oder neuer sehen. Dieses Repo ist mit 3.12 geprüft.

**Typische Fehler.** „python wurde nicht gefunden“: der PATH-Haken fehlt, oder das Terminal war schon offen und kennt die neue Installation nicht. Schließe das Terminal und öffne es neu. Auf dem Mac zeigt `python` manchmal auf etwas Altes. Nimm `python3`.

Offizielle Quelle: [Python-Downloads](https://www.python.org/downloads/).

## venv, die virtuelle Umgebung

**Was es ist.** `venv` ist ein eigener Ordner namens `.venv` mit einer eigenen Python-Kopie für genau dieses Projekt. Die Abkürzung steht für virtual environment, also virtuelle Umgebung.

**Warum.** Sonst landen Pakete für dieses Projekt in der Python-Installation des ganzen Rechners und vermischen sich mit anderen Projekten. Die Umgebung hält sie beieinander. Du kannst den Ordner löschen und sauber neu anfangen.

**Alle Systeme, im Ordner `agent-system`.** Unter Windows `py -3`, sonst `python3`.

```bash
python3 -m venv .venv
```

`-m venv` heißt: starte das mitgelieferte Modul `venv`. Ein Modul ist eine Python-Datei oder ein Paket, das du aufrufen kannst.

**Aktivieren, Windows PowerShell.**

```powershell
.venv\Scripts\Activate.ps1
```

Wenn PowerShell Skripte ablehnt, ist die Ausführungsrichtlinie streng. Das ist eine Schutzregel. Für das aktuelle Fenster kannst du sie so lockern und danach noch einmal aktivieren:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

**Aktivieren, Windows Eingabeaufforderung.**

```bat
.venv\Scripts\activate.bat
```

**Aktivieren, Mac und Linux.**

```bash
source .venv/bin/activate
```

**Prüfen.** Vor der Zeile steht `(.venv)`. Dieser Zusatz heißt: Befehle wie `python` und `pip` gelten jetzt für das Projekt.

```bash
python -m pip --version
```

**Typische Fehler.** Du aktivierst im falschen Ordner, dann findet er `.venv` nicht. `cd` wechselt den Ordner. `cd agent-system` und noch einmal aktivieren. Unter Windows blockt die Richtlinie das Aktivieren. Nutze den Befehl oben, er gilt nur für dieses eine Fenster.

Quelle: [venv in der Python-Doku](https://docs.python.org/3/library/venv.html).

## pip

**Was es ist.** pip installiert Python-Pakete. Ein Paket ist ein vorbereitetes Stück Code, das jemand sonst geschrieben hat, mit einer Versionsnummer.

**Warum.** Das Beispiel braucht drei direkte Pakete: eines für die `.env`, eines für den Wecker, eines für die Tests. pip holt sie in die aktive Umgebung.

**Installieren.** pip kommt mit dem Python von python.org und mit den Paketen `python3-pip` auf Linux mit. Du installierst es nicht noch einmal aus einer fremden Website.

**Im aktivierten Ordner `agent-system`.**

```bash
python -m pip install -r requirements.txt
```

`-r` liest die Liste in der Datei. `python -m pip` stellt sicher, dass du das pip der Umgebung triffst und nicht ein anderes.

**Prüfen.**

```bash
python -m pip show python-dotenv
```

Du siehst Name, Version und den Pfad irgendwo unter `.venv`.

**Typische Fehler.** „No module named pip“: auf Linux fehlt `python3-pip`, installiere es mit apt und bau die Umgebung neu. Ohne aktives `(.venv)` landen Pakete an einem anderen Ort. Rechtefehler (`permission denied`) heißen fast immer: du bist nicht in der Umgebung und pip will ins System schreiben. Aktivieren, nicht `sudo pip` benutzen.

Quellen: [pip Installation](https://pip.pypa.io/en/stable/installation/) und [pip install](https://pip.pypa.io/en/stable/cli/pip_install/).

## Node.js und npm

**Was es ist.** Node führt JavaScript außerhalb des Browsers aus. JavaScript ist die Sprache, in der die Lern-Website geschrieben ist. npm ist der Paketdienst dafür, ähnlich wie pip für Python.

**Warum.** Die Website in `web/` wird mit Vite gebaut. Vite ist das Werkzeug, das die Seite für den Browser zusammenschiebt. Claude Code, falls du es später nutzt, braucht ebenfalls eine aktuelle Umgebung. Für den reinen Python-Papiertest brauchst du Node nicht.

**Installieren.** Öffne [nodejs.org/en/download](https://nodejs.org/en/download) und nimm die LTS-Ausgabe. LTS heißt Long Term Support, also die Ausgabe, die länger gepflegt wird. Installiere sie mit dem Installer deines Systems. Auf dem Mac kannst du alternativ Homebrew nutzen, wenn du es schon hast. Auf Linux nimm die Anleitung derselben Seite, damit du keine veraltete Distribution-Paketversion erwischst.

Wer mehrere Node-Versionen parallel halten will, kann später [nvm](https://github.com/nvm-sh/nvm) ansehen. Am ersten Tag reicht der Installer.

**Prüfen.** Terminal neu öffnen, dann:

```bash
node --version
npm --version
```

Beide zeigen eine Versionsnummer. Für diese Lernseite reicht eine aktuelle Node-20- oder Node-22-Linie.

**Typische Fehler.** „node wurde nicht gefunden“: Terminal war während der Installation schon offen. Neu öffnen. Auf Ubuntu liegt manchmal ein altes `node` ohne npm. Nimm die aktuelle LTS von der verlinkten Seite.

## Git

**Was es ist.** Git merkt sich Änderungen an Dateien in einer Kette von Commits. Ein Commit ist ein gespeicherter Stand mit einer Nachricht, was du geändert hast. Ein Repository ist der Ordner samt dieser Geschichte.

**Warum.** Du kannst einen Stand zurückholen, wenn ein Versuch schiefgeht. GitHub Actions, der Zeitplan auf GitHub, setzt Git voraus. Die Lernseite selbst läuft auch ohne einen neuen Commit.

**Windows und Mac.** Installer von [git-scm.com/downloads](https://git-scm.com/downloads). Auf dem Mac kannst du auch im Terminal `git --version` tippen. macOS bietet dann oft die Entwickler-Werkzeuge an. Die darfst du installieren.

**Linux.** Git steckt in dem apt- oder dnf-Befehl von oben. Wenn es fehlt: `sudo apt install git` oder `sudo dnf install git`.

**Prüfen.**

```bash
git --version
```

Einmalig sagst du Git, welcher Name an deinen Commits stehen soll. Nimm einen Namen, den du zeigen willst, und eine Adresse, die du kontrollierst. Für Übungen reicht ein Beispiel:

```bash
git config --global user.name "Dein Name"
git config --global user.email "you@example.com"
```

**Typische Fehler.** Git fragt nach einem Editor und du landest in Vim, einem sehr alten Texteditor. Tippe `:q` und Enter, um ihn zu verlassen, oder setze einen anderen Editor später. „fatal: not a git repository“ heißt: in diesem Ordner gibt es noch keine Geschichte. Das ist in Ordnung, solange du nur das Beispiel startest.

Quellen: [Git installieren](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git) und [erster Git-Name](https://git-scm.com/book/en/v2/Getting-Started-First-Time-Git-Setup).

## Docker, erst später

**Was es ist.** Docker packt ein Programm samt seiner Umgebung in ein Image. Ein Image ist eine Vorlage. Ein Container ist eine laufende Kopie davon. `docker-compose.yml` beschreibt, wie diese Kopie starten soll.

**Warum.** Du kannst die Demo in einer sauberen Schachtel starten, die deinem übrigen System nichts installiert. Für den ersten Agenten ist das zusätzlicher Aufwand. Die Dateien `Dockerfile` und `docker-compose.yml` liegen bereit, sie sind kein Produktionsserver.

**Installieren.** Folge [Docker: Get Started](https://docs.docker.com/get-started/get-docker/). Auf Windows und Mac ist das meist Docker Desktop: [docs.docker.com/desktop](https://docs.docker.com/desktop/). Auf Ubuntu gibt es die Engine-Anleitung: [Engine auf Ubuntu](https://docs.docker.com/engine/install/ubuntu/).

**Prüfen.**

```bash
docker --version
```

Im Ordner `agent-system`, wenn du es ausprobieren willst:

```bash
docker compose up --build
```

Der Container druckt die Demo und endet. Es wird kein Port nach außen gestellt. Ein Port ist eine Türnummer, unter der ein Dienst im Netz erreichbar ist.

**Typische Fehler.** „docker: command not found“: Docker Desktop läuft nicht, oder das Terminal kennt ihn nach der Installation noch nicht. „permission denied“ auf Linux: dein Benutzer ist nicht in der Gruppe `docker`. Die Engine-Doku erklärt die Gruppe. Starte den Rechner danach neu, wenn die Gruppe sonst nicht greift.

## VS Code oder Cursor

**Was es ist.** Beides sind Editoren: Programme, in denen du Ordner, Dateien und ein Terminal nebeneinander siehst. VS Code kommt von Microsoft. Cursor ist ein Editor mit eingebauter KI-Hilfe. Du brauchst einen von beiden, nicht beide.

**Warum.** Du liest den Agenten-Code mit Farbschema und Zeilennummern, und das Terminal sitzt unten im selben Fenster. Die Seite selbst kannst du auch ohne Editor im Browser ansehen, sobald sie gebaut ist.

**Installieren.** [VS Code Download](https://code.visualstudio.com/download) oder [Cursor Download](https://cursor.com/download). Starte den Editor und öffne den Ordner des Repositories, also den Ordner, der `agent-system` und `docs` enthält. Nicht nur eine einzelne Datei.

**Prüfen.** Unten kannst du ein Terminal öffnen. In VS Code steht das unter [Terminal in VS Code](https://code.visualstudio.com/docs/terminal/basics). Dort sollte `(.venv)` erscheinen, wenn du die Umgebung aktiviert hast. Die Übersicht von Cursor liegt unter [cursor.com/docs](https://cursor.com/docs).

**Typische Fehler.** Du öffnest den Ordner `agents` allein. Dann findet das Terminal `requirements.txt` nicht, weil die eine Ebene höher liegt. Öffne den Projektordner. Ein roter Python-Hinweis „Interpreter fehlt“ löst du, indem du den Interpreter aus `.venv` wählst.

## Claude Code

**Was es ist.** Claude Code ist ein Assistent von Anthropic für das Terminal. Er kann Dateien in deinem Projekt lesen und Änderungen vorschlagen. Er ist kein Ersatz für dein Urteil.

**Warum.** Wenn die Werkstatt läuft, kann er dir helfen, einen vierten Agenten nach dem vorhandenen Muster anzulegen. Er soll keine Texte veröffentlichen und keine echten Aufträge erfinden. Sag ihm das in dem Satz, den du ihm gibst.

**Installieren.** Öffne die aktuelle Anleitung und kopiere den Befehl von dort, nicht aus einem alten Forum: [Claude Code einrichten](https://code.claude.com/docs/en/setup) und [Schnellstart](https://code.claude.com/docs/en/quickstart). Zum Zeitpunkt dieser Seite lautet der empfohlene Weg:

Mac, Linux oder WSL (Windows mit einem Linux darin):

```bash
curl -fsSL https://claude.ai/install.sh | bash
```

Windows PowerShell:

```powershell
irm https://claude.ai/install.ps1 | iex
```

Es gibt auch Homebrew (`brew install --cask claude-code`) und WinGet (`winget install Anthropic.ClaudeCode`). Die verlinkte Seite sagt, welcher Weg sich gerade automatisch aktualisiert.

**Prüfen.** Terminal neu öffnen.

```bash
claude --version
```

Du siehst eine Versionsnummer. Im Ordner `agent-system` startest du ihn mit `claude`.

**Typische Fehler.** „claude wurde nicht gefunden“: das Terminal kennt den neuen Pfad noch nicht. Die Setup-Seite hat einen Abschnitt dazu. Eine Meldung, dass `&&` kein Trenner sei, heißt: du bist in PowerShell und hast einen Befehl für die Eingabeaufforderung benutzt. Nimm den PowerShell-Befehl. Claude Code kann Kosten erzeugen, sobald es ein echtes Modell aufruft. Lies die Preise beim Anbieter, bevor du lange Aufträge stellst.

## Das Beispiel zum ersten Mal starten

Wenn Python, venv und pip stehen, bist du fertig für den nächsten Schritt. Die genauen Befehle und was du sehen sollst, stehen in [Erster Agent](06-erster-agent.md).
