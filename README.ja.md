# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) **JSON Schema** と **XML Schema (XSD)** から、LLM（DeepSeek）で JSON / XML のサンプルデータを生成し、**結果をすべてスキーマに対して検証する**デスクトップ編集器です。

**最新リリース:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

**JSON Schema** と **XML Schema (XSD)** から、LLM（DeepSeek）で JSON / XML のサンプルデータを生成し、**結果をすべてスキーマに対して検証する**デスクトップ編集器です。モデル出力が検証に失敗すると、検証エラーがモデルに戻り、文書が通るまで設定回数まで再試行します。UI はネイティブウィンドウ（pywebview）またはブラウザで表示されるローカル FastAPI Web アプリです。UI は中国語です。

## スクリーンショット

![メインエディター](assets/screenshot-main.png)

*メインエディター*

![検証](assets/screenshot-validation.png)

*検証*

![JSON Schema テンプレート](assets/screenshot-json-schema.png)

*エディターで JSON Schema テンプレートを選択*

## 機能

- **2 種のスキーマ**：JSON Schema（`jsonschema` で検証）と XSD（`xmlschema` で検証）。自動判定されます。XSD では、スキーマのグローバル要素からルート要素を選びます。
- **生成 → 検証 → 修復のループ**：各試行は検証され、失敗はフィードバックとして返されます（既定の最大は 4 回）。進捗はサーバ送信イベントでログに流れ、実行を停止できます。
- **モデル設定**：API キー（または `DEEPSEEK_API_KEY`）、モデル（`deepseek-chat` / `deepseek-reasoner`）、Base URL、temperature、最大試行回数、および自由文の生成指示。
- **編集器**：スキーマと生成データの CodeMirror 編集器。構文強調、リント、括弧照合、XML タグ折りたたみ。スキーマファイルを開く、整形、手動編集後の再検証、ダウンロード。
- **検証報告**：合格 / 不合格バッジと、パス、行、メッセージ付きのエラー表。
- **表示**：JSON 出力を JSON、YAML、TOML として表示。
- **同梱例**：Palantir 風のオントロジー XSD と Palantir 風のオブジェクト集合 JSON Schema。それぞれに推奨の指示があります。
- スクリプトとエンドツーエンド確認向けの **ヘッドレス CLI**。
- **インストーラー**：GitHub Actions 経由で、Windows（Inno Setup インストーラー）、macOS（`.dmg`）、Linux（`.deb`）向けの PyInstaller 構築。

## 動作環境

- Python ≥ 3.10、FastAPI + Uvicorn、httpx（JSON モードの DeepSeek チャット補完）
- jsonschema、xmlschema、PyYAML、tomli-w
- フロントエンド：同梱の CodeMirror 5 付きの素の HTML / CSS / JS
- デスクトップウィンドウ：pywebview（任意の追加 `desktop`）。パッケージングは PyInstaller
- 開発ツール：pytest、ruff、mypy（strict）

## インストール

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## 使い方

```bash
pip install -e .
python -m schema_data_forge.web            # --host が使えます
```

## 設定

| 設定 | 場所 | 既定 |
| --- | --- | --- |
| API キー | UI 欄、または環境変数 `DEEPSEEK_API_KEY` | — |
| モデル | UI / `--model` | `deepseek-chat` |
| ベース URL | UI | `https://api.deepseek.com` |
| Temperature | UI / `--temperature` | `0.4` |
| 最大試行回数 | UI / `--max-attempts` | `4` |
| Web ホスト / ポート | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## 技術スタック

- Python ≥ 3.10、FastAPI + Uvicorn、httpx（JSON モードの DeepSeek chat completions）
- jsonschema、xmlschema、PyYAML、tomli-w
- フロントエンド：同梱の CodeMirror 5 を使った素の HTML / CSS / JS
- デスクトップウィンドウ：pywebview（任意の追加デスクトップ）。パッケージは PyInstaller
- 開発ツール：pytest、ruff、mypy（strict）

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。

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

