# Schema Data Forge

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) A desktop editor that generates JSON / XML sample data from **JSON Schema** and **XML Schema (XSD)** with an LLM (DeepSeek), and **validates every result against the schema**.

**Latest release:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

A desktop editor that generates JSON / XML sample data from **JSON Schema** and **XML Schema (XSD)** with an LLM (DeepSeek), and **validates every result against the schema**. If the model's output fails validation, the validation errors go back to the model and it retries, up to a set number of attempts, until the document passes. The UI is a local FastAPI web app shown in a native window (pywebview) or in your browser. The UI is in Chinese.

## Screenshots

![Main editor](assets/screenshot-main.png)

*Main editor*

![Validation](assets/screenshot-validation.png)

*Validation*

![JSON Schema template](assets/screenshot-json-schema.png)

*JSON Schema template selected in the editor*

## Features

- **Two schema types**: JSON Schema (validated with `jsonschema`) and XSD (validated with `xmlschema`), auto-detected; for XSD you pick the root element from the schema's global elements.
- **Generate → validate → repair loop**: each attempt is validated, and failures are sent back as feedback (default max 4 attempts). Progress streams to the log over server-sent events, and you can stop a run.
- **Model settings**: API key (or `DEEPSEEK_API_KEY`), model (`deepseek-chat` / `deepseek-reasoner`), base URL, temperature, max attempts, plus free-text generation instructions.
- **Editors**: CodeMirror editors for the schema and the generated data, with syntax highlighting, linting, bracket matching and XML tag folding; open a schema file, format, re-validate after manual edits, download.
- **Validation report**: a pass/fail badge and a table of errors with path, line and message.
- **Views**: show JSON output as JSON, YAML or TOML.
- **Bundled examples**: a Palantir-style ontology XSD and a Palantir-style object-set JSON Schema, each with suggested instructions.
- **Headless CLI** for scripting and end-to-end checks.
- **Installers**: PyInstaller builds for Windows (Inno Setup installer), macOS (`.dmg`) and Linux (`.deb`) through GitHub Actions.

## Requirements

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (DeepSeek chat completions in JSON mode)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front end: plain HTML / CSS / JS with vendored CodeMirror 5
- Desktop window: pywebview (optional extra `desktop`); packaging with PyInstaller
- Dev tools: pytest, ruff, mypy (strict)

## Installation

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## Usage

```bash
pip install -e .
python -m schema_data_forge.web            # --host is available
```

## Configuration

| Setting | Where | Default |
| --- | --- | --- |
| API key | UI field, or env `DEEPSEEK_API_KEY` | — |
| Model | UI / `--model` | `deepseek-chat` |
| Base URL | UI | `https://api.deepseek.com` |
| Temperature | UI / `--temperature` | `0.4` |
| Max attempts | UI / `--max-attempts` | `4` |
| Web host / port | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## Tech stack

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (DeepSeek chat completions in JSON mode)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front end: plain HTML / CSS / JS with vendored CodeMirror 5
- Desktop window: pywebview (optional extra desktop); packaging with PyInstaller
- Dev tools: pytest, ruff, mypy (strict)

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/schema-data-forge/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.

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

