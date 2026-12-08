# DSCB230 | Übung zur Qualitätssicherung

Vorlage für Übung 3.2 *Verfahren zur Qualitätssicherung* (Hochschule Karlsruhe, Fakultät IWI).

> **So verwenden Sie diese Vorlage:** Eine Person der Gruppe klickt oben rechts auf **Use this template** →
> **Create a new repository**, wählt den **eigenen Account** als Owner, vergibt den Namen
> `dscb230-qs-<gruppenname>` und stellt die Sichtbarkeit auf **Public**.
> Die weiteren Schritte stehen im Übungs-Notebook 3.2.

## Inhalt

| Datei | Zweck |
|---|---|
| `statistik.py` | Kennzahlen für Messreihen: enthält absichtlich Fehler |
| `tests/test_statistik.py` | erste Tests mit pytest; hier ergänzen Sie weitere |
| `pyproject.toml` | Konfiguration für Ruff, mypy, pytest und coverage |
| `requirements.txt` | benötigte Werkzeuge |
| `.github/workflows/qs.yml` | GitHub Actions: prüft jeden Push und jeden Pull Request |
| `ruleset-main.json` | Schutz von `main`: Pull Request, Freigabe und grüner Testlauf |
| `.github/pull_request_template.md` | Vorlage für die Beschreibung eines Pull Requests |

## Lokal prüfen

```bash
pip install -r requirements.txt
ruff check .
ruff format --check .
mypy
pytest --cov
```

## Spielregeln

- `main` ist geschützt: Änderungen kommen nur über einen **Pull Request** dorthin.
- Ein Pull Request lässt sich erst zusammenführen, wenn der Testlauf **grün** ist und eine andere Person ihn **freigegeben** hat.
- In dieses öffentliche Repository gehören **GitHub-Benutzernamen**, keine Klarnamen, und keine Daten oder Zugangsdaten.
