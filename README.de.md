# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) Ein Desktop-Editor, der JSON- / XML-Beispieldaten aus **JSON Schema** und **XML Schema (XSD)** mit einem LLM (DeepSeek) erzeugt und **jedes Ergebnis gegen das Schema prüft**.

**Aktuelle Version:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

Ein Desktop-Editor, der JSON- / XML-Beispieldaten aus **JSON Schema** und **XML Schema (XSD)** mit einem LLM (DeepSeek) erzeugt und **jedes Ergebnis gegen das Schema prüft**. Schlägt die Modellausgabe bei der Prüfung fehl, gehen die Fehler zurück an das Modell und es wiederholt den Versuch, bis zu einer festgelegten Anzahl, bis das Dokument besteht. Die Oberfläche ist eine lokale FastAPI-Web-App, die in einem nativen Fenster (pywebview) oder im Browser angezeigt wird. Die Oberfläche ist auf Chinesisch.

## Screenshots

![Haupteditor](assets/screenshot-main.png)

*Haupteditor*

![Validierung](assets/screenshot-validation.png)

*Validierung*

![JSON-Schema-Vorlage](assets/screenshot-json-schema.png)

*JSON-Schema-Vorlage im Editor ausgewählt*

## Funktionen

- **Zwei Schemaarten**: JSON Schema (geprüft mit `jsonschema`) und XSD (geprüft mit `xmlschema`), automatisch erkannt; bei XSD wählen Sie das Wurzelelement aus den globalen Elementen des Schemas.
- **Schleife Erzeugen → Prüfen → Reparieren**: jeder Versuch wird geprüft und Fehlschläge werden als Rückmeldung zurückgeschickt (standardmäßig höchstens 4 Versuche). Der Fortschritt wird per vom Server gesendeten Ereignissen ins Protokoll gestreamt, und Sie können einen Lauf anhalten.
- **Modelleinstellungen**: API-Schlüssel (oder `DEEPSEEK_API_KEY`), Modell (`deepseek-chat` / `deepseek-reasoner`), Basis-URL, temperature, maximale Versuche, plus Erzeugungsanweisungen in Freitext.
- **Editoren**: CodeMirror-Editoren für das Schema und die erzeugten Daten, mit Syntaxhervorhebung, Prüfung, Klammerabgleich und XML-Tag-Faltung; eine Schemadatei öffnen, formatieren, nach manuellen Änderungen erneut prüfen, herunterladen.
- **Prüfbericht**: ein Bestehen/Nichtbestehen-Abzeichen und eine Fehlertabelle mit Pfad, Zeile und Meldung.
- **Ansichten**: JSON-Ausgabe als JSON, YAML oder TOML anzeigen.
- **Mitgelieferte Beispiele**: ein Ontologie-XSD im Palantir-Stil und ein Objektmengen-JSON-Schema im Palantir-Stil, jeweils mit vorgeschlagenen Anweisungen.
- **Kopfzeilenlose CLI** für Skripte und Ende-zu-Ende-Prüfungen.
- **Installer**: PyInstaller-Erstellungen für Windows (Inno-Setup-Installer), macOS (`.dmg`) und Linux (`.deb`) über GitHub Actions.

## Voraussetzungen

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (DeepSeek-Chat-Vervollständigungen im JSON-Modus)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-End: schlichtes HTML / CSS / JS mit mitgeliefertem CodeMirror 5
- Desktop-Fenster: pywebview (optionales Extra `desktop`); Paketierung mit PyInstaller
- Entwicklungswerkzeuge: pytest, ruff, mypy (strict)

## Installation

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## Verwendung

```bash
pip install -e .
python -m schema_data_forge.web            # --host verwendbar
```

## Konfiguration

| Einstellung | Wo | Standard |
| --- | --- | --- |
| API-Schlüssel | UI-Feld oder Umgebung `DEEPSEEK_API_KEY` | — |
| Modell | UI / `--model` | `deepseek-chat` |
| Basis-URL | UI | `https://api.deepseek.com` |
| Temperatur | UI / `--temperature` | `0.4` |
| Max. Versuche | UI / `--max-attempts` | `4` |
| Web-Host / Port | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## Technik

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (DeepSeek-Chat-Vervollständigungen im JSON-Modus)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-End: einfaches HTML / CSS / JS mit mitgeliefertem CodeMirror 5
- Desktop-Fenster: pywebview (optionaler zusätzlicher Desktop); Verpackung mit PyInstaller
- Entwicklungswerkzeuge: pytest, ruff, mypy (strict)

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Repository enthält keine LICENSE-Datei; die Lizenz ist daher nicht angegeben.

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/schema-data-forge/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/schema-data-forge/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）

