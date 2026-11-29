# agent-system

Das kleine lauffähige Beispiel zur CR404 Nexus Academy: eine Leitung, drei Agenten, ein Papiertest.

Die langen Erklärungen stehen im Ordner `docs` eine Ebene höher. Der kürzeste Start, im aktivierten virtuellen Umfeld:

```bash
python -m pip install -r requirements.txt
python -m orchestrator.main --demo
python -m pytest
```

`TRADING_MODE` bleibt `paper`. Es wird keine Börse kontaktiert und nichts veröffentlicht. Echte Schlüssel gehören in `.env`, nie in Git. Die Vorlage ist `.env.example`.
