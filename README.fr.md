# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) Un éditeur de bureau qui génère des données d'exemple JSON / XML à partir de **JSON Schema** et **XML Schema (XSD)** avec un LLM (DeepSeek), et **valide chaque résultat par rapport au schéma**.

**Dernière version:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

Un éditeur de bureau qui génère des données d'exemple JSON / XML à partir de **JSON Schema** et **XML Schema (XSD)** avec un LLM (DeepSeek), et **valide chaque résultat par rapport au schéma**. Si la sortie du modèle échoue à la validation, les erreurs reviennent au modèle et il réessaie, jusqu'à un nombre d'essais fixé, jusqu'à ce que le document passe. L'IU est une application web FastAPI locale affichée dans une fenêtre native (pywebview) ou dans le navigateur. L'IU est en chinois.

## Captures d'écran

![Éditeur principal](assets/screenshot-main.png)

*Éditeur principal*

![Validation](assets/screenshot-validation.png)

*Validation*

![Modèle JSON Schema](assets/screenshot-json-schema.png)

*Modèle JSON Schema sélectionné dans l’éditeur*

## Fonctionnalités

- **Deux types de schéma** : JSON Schema (validé avec `jsonschema`) et XSD (validé avec `xmlschema`), détectés automatiquement ; pour XSD vous choisissez l'élément racine parmi les éléments globaux du schéma.
- **Boucle générer → valider → réparer** : chaque essai est validé et les échecs sont renvoyés comme retour (maximum par défaut 4 essais). La progression est diffusée vers le journal par des événements envoyés par le serveur, et vous pouvez arrêter une exécution.
- **Paramètres du modèle** : clé API (ou `DEEPSEEK_API_KEY`), modèle (`deepseek-chat` / `deepseek-reasoner`), URL de base, temperature, nombre maximal de tentatives, plus des instructions de génération en texte libre.
- **Éditeurs** : éditeurs CodeMirror pour le schéma et les données générées, avec coloration syntaxique, analyse, appariement des parenthèses et repli des balises XML ; ouvrir un fichier de schéma, formater, revalider après des éditions manuelles, télécharger.
- **Rapport de validation** : un insigne réussite/échec et un tableau d'erreurs avec chemin, ligne et message.
- **Vues** : afficher la sortie JSON en JSON, YAML ou TOML.
- **Exemples inclus** : un XSD d'ontologie façon Palantir et un JSON Schema d'ensemble d'objets façon Palantir, chacun avec des instructions suggérées.
- **CLI sans interface** pour les scripts et les contrôles de bout en bout.
- **Installeurs** : constructions PyInstaller pour Windows (installeur Inno Setup), macOS (`.dmg`) et Linux (`.deb`) via GitHub Actions.

## Prérequis

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (complétions de discussion DeepSeek en mode JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-end : HTML / CSS / JS simple avec CodeMirror 5 fourni
- Fenêtre de bureau : pywebview (extra facultatif `desktop`) ; empaquetage avec PyInstaller
- Outils de développement : pytest, ruff, mypy (strict)

## Installation

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## Utilisation

```bash
pip install -e .
python -m schema_data_forge.web            # --host utilisable
```

## Configuration

| Réglage | Où | Par défaut |
| --- | --- | --- |
| Clé d'API | Champ de l'IU, ou env `DEEPSEEK_API_KEY` | — |
| Modèle | IU / `--model` | `deepseek-chat` |
| URL de base | IU | `https://api.deepseek.com` |
| Température | IU / `--temperature` | `0.4` |
| Tentatives max | IU / `--max-attempts` | `4` |
| Hôte / port web | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## Pile technique

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (complétions de discussion DeepSeek en mode JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-end : HTML / CSS / JS simple avec CodeMirror 5 fourni
- Fenêtre de bureau : pywebview (bureau supplémentaire facultatif) ; empaquetage avec PyInstaller
- Outils de développement : pytest, ruff, mypy (strict)

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.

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

