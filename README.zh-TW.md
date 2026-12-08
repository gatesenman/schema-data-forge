# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

[English](README.md) | **簡體中文** 一個桌面編輯器：用大模型（DeepSeek）根據 **JSON Schema** 和 **XML Schema（XSD）** 生成 JSON / XML 示例資料，並且**每次結果都強制經過 Schema 校驗**。模型輸出沒通過校驗時，會把校驗錯誤反饋給模型重新生成，直到通過或達到最大嘗試次數。介面是一個本地 FastAPI Web 應用，可以在原生窗口（pywebview）或瀏覽器中打開。

**最新發行版:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

[English](README.md) | **簡體中文**

一個桌面編輯器：用大模型（DeepSeek）根據 **JSON Schema** 和 **XML Schema（XSD）** 生成 JSON / XML 示例資料，並且**每次結果都強制經過 Schema 校驗**。模型輸出沒通過校驗時，會把校驗錯誤反饋給模型重新生成，直到通過或達到最大嘗試次數。介面是一個本地 FastAPI Web 應用，可以在原生窗口（pywebview）或瀏覽器中打開。

- **兩種 Schema**：JSON Schema（`jsonschema` 校驗）與 XSD（`xmlschema` 校驗），自動識別；XSD 可從全局元素中選擇根元素。
- **生成 → 校驗 → 修復循環**：每次生成都做校驗，失敗時把錯誤反饋給模型重試（預設最多 4 次）；進度通過 SSE 即時寫入日誌，可隨時停止。
- **模型設定**：API Key（或環境變量 `DEEPSEEK_API_KEY`）、模型（`deepseek-chat` / `deepseek-reasoner`）、Base URL、Temperature、最大嘗試次數，以及自由填寫的生成要求。
- **編輯器**：Schema 與生成資料均使用 CodeMirror，支持語法高亮、Lint、括號匹配、XML 摺疊；可打開 Schema 文件、格式化、手動修改後重新校驗、下載。
- **校驗報告**：通過 / 失敗徽標，以及包含位置、行號、錯誤資訊的錯誤表。
- **視圖切換**：JSON 結果可切換爲 JSON、YAML、TOML 顯示。
- **內建示例**：Palantir 風格本體模型 XSD 與 Palantir 風格對象集合 JSON Schema，並附推薦生成要求。
- **命令行**：無介面生成，便於腳本和端到端檢查。
- **安裝包**：GitHub Actions 用 PyInstaller 構建 Windows（Inno Setup 安裝程序）、macOS（`.dmg`）、Linux（`.deb`）。

以下截圖爲 `python -m schema_data_forge.web` 啓動後由無頭 Chromium 實拍。由於沒有 DeepSeek API Key，截圖展示的是對倉庫測試樣例 `tests/data/palantir_ontology_valid.xml`（以及故意加入兩處錯誤的副本）的校驗，而不是真實的 AI 生成結果。

| 主介面（已載入 XSD 示例） | 校驗通過 |
| --- | --- |
| **校驗錯誤（位置 / 行號 / 資訊）** | **未配置 API Key 時點擊生成** |

## 介面截圖

![主編輯器](assets/screenshot-main.png)

*主編輯器*

![校驗](assets/screenshot-validation.png)

*校驗*

![JSON Schema 模板](assets/screenshot-json-schema.png)

*編輯器中選中 JSON Schema 模板*

## 功能特色

- **兩種 Schema**：JSON Schema（`jsonschema` 校驗）與 XSD（`xmlschema` 校驗），自動識別；XSD 可從全局元素中選擇根元素。
- **生成 → 校驗 → 修復循環**：每次生成都做校驗，失敗時把錯誤反饋給模型重試（預設最多 4 次）；進度通過 SSE 即時寫入日誌，可隨時停止。
- **模型設定**：API Key（或環境變量 `DEEPSEEK_API_KEY`）、模型（`deepseek-chat` / `deepseek-reasoner`）、Base URL、Temperature、最大嘗試次數，以及自由填寫的生成要求。
- **編輯器**：Schema 與生成資料均使用 CodeMirror，支持語法高亮、Lint、括號匹配、XML 摺疊；可打開 Schema 文件、格式化、手動修改後重新校驗、下載。
- **校驗報告**：通過 / 失敗徽標，以及包含位置、行號、錯誤資訊的錯誤表。
- **視圖切換**：JSON 結果可切換爲 JSON、YAML、TOML 顯示。
- **內建示例**：Palantir 風格本體模型 XSD 與 Palantir 風格對象集合 JSON Schema，並附推薦生成要求。
- **命令行**：無介面生成，便於腳本和端到端檢查。
- **安裝包**：GitHub Actions 用 PyInstaller 構建 Windows（Inno Setup 安裝程序）、macOS（`.dmg`）、Linux（`.deb`）。

## 執行環境

- Python ≥ 3.10，FastAPI + Uvicorn，httpx（以 JSON 模式調用 DeepSeek Chat Completions）
- jsonschema、xmlschema、PyYAML、tomli-w
- 前端：原生 HTML / CSS / JS + 內建 CodeMirror 5
- 桌面窗口：pywebview（可選依賴 `desktop`），PyInstaller 打包
- 開發工具：pytest、ruff、mypy（strict）

## 安裝

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows：.venv\Scripts\activate

```

## 使用說明

--port 修改

## 設定

| 配置項 | 位置 | 預設值 |
| --- | --- | --- |
| API Key | 介面輸入，或環境變量 `DEEPSEEK_API_KEY` | — |
| 模型 | 介面 / `--model` | `deepseek-chat` |
| Base URL | 介面 | `https://api.deepseek.com` |
| Temperature | 介面 / `--temperature` | `0.4` |
| 最大嘗試次數 | 介面 / `--max-attempts` | `4` |
| Web 地址 / 連接埠 | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## 技術棧

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (DeepSeek chat completions in JSON mode)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front end: plain HTML / CSS / JS with vendored CodeMirror 5
- Desktop window: pywebview (optional extra desktop); packaging with PyInstaller
- Dev tools: pytest, ruff, mypy (strict)

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/schema-data-forge/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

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

