import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCAN_PATH = ROOT / "scripts" / "scan_personal_data.py"


def load_scanner():
    spec = importlib.util.spec_from_file_location("scan_personal_data", SCAN_PATH)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_repository_is_clean():
    scanner = load_scanner()
    assert scanner.scan(ROOT) == []


def test_scanner_flags_a_planted_string_and_allows_the_readme_credit(tmp_path):
    scanner = load_scanner()
    planted = tmp_path / "notes.txt"
    planted.write_text("kontakt " + scanner.BARE_DOMAIN + " ende\n", encoding="utf-8")
    assert scanner.scan(tmp_path)

    readme = tmp_path / "README.md"
    readme.write_text("GitHub-Nutzername: " + scanner.USERNAME + "\n", encoding="utf-8")
    assert scanner.scan(tmp_path)  # die notes.txt bleibt
    planted.unlink()
    assert scanner.scan(tmp_path) == []

    readme.write_text("repo " + scanner.USERNAME + "/agent-system\n", encoding="utf-8")
    assert scanner.scan(tmp_path)

    other = tmp_path / "other.md"
    readme.write_text("sauber\n", encoding="utf-8")
    other.write_text(scanner.USERNAME + "\n", encoding="utf-8")
    assert scanner.scan(tmp_path)

    other.write_text("https://github.com/" + scanner.USERNAME + "\n", encoding="utf-8")
    assert scanner.scan(tmp_path) == []
    other.write_text("https://github.com/" + scanner.USERNAME + "/private\n", encoding="utf-8")
    assert scanner.scan(tmp_path)
