# Schema Data Forge

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

[English](README.md) | **简体中文** 一个桌面编辑器：用大模型（DeepSeek）根据 **JSON Schema** 和 **XML Schema（XSD）** 生成 JSON / XML 示例数据，并且**每次结果都强制经过 Schema 校验**。模型输出没通过校验时，会把校验错误反馈给模型重新生成，直到通过或达到最大尝试次数。界面是一个本地 FastAPI Web 应用，可以在原生窗口（pywebview）或浏览器中打开。

**最新发行版:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

[English](README.md) | **简体中文**

一个桌面编辑器：用大模型（DeepSeek）根据 **JSON Schema** 和 **XML Schema（XSD）** 生成 JSON / XML 示例数据，并且**每次结果都强制经过 Schema 校验**。模型输出没通过校验时，会把校验错误反馈给模型重新生成，直到通过或达到最大尝试次数。界面是一个本地 FastAPI Web 应用，可以在原生窗口（pywebview）或浏览器中打开。

- **两种 Schema**：JSON Schema（`jsonschema` 校验）与 XSD（`xmlschema` 校验），自动识别；XSD 可从全局元素中选择根元素。
- **生成 → 校验 → 修复循环**：每次生成都做校验，失败时把错误反馈给模型重试（默认最多 4 次）；进度通过 SSE 实时写入日志，可随时停止。
- **模型设置**：API Key（或环境变量 `DEEPSEEK_API_KEY`）、模型（`deepseek-chat` / `deepseek-reasoner`）、Base URL、Temperature、最大尝试次数，以及自由填写的生成要求。
- **编辑器**：Schema 与生成数据均使用 CodeMirror，支持语法高亮、Lint、括号匹配、XML 折叠；可打开 Schema 文件、格式化、手动修改后重新校验、下载。
- **校验报告**：通过 / 失败徽标，以及包含位置、行号、错误信息的错误表。
- **视图切换**：JSON 结果可切换为 JSON、YAML、TOML 显示。
- **内置示例**：Palantir 风格本体模型 XSD 与 Palantir 风格对象集合 JSON Schema，并附推荐生成要求。
- **命令行**：无界面生成，便于脚本和端到端检查。
- **安装包**：GitHub Actions 用 PyInstaller 构建 Windows（Inno Setup 安装程序）、macOS（`.dmg`）、Linux（`.deb`）。

以下截图为 `python -m schema_data_forge.web` 启动后由无头 Chromium 实拍。由于没有 DeepSeek API Key，截图展示的是对仓库测试样例 `tests/data/palantir_ontology_valid.xml`（以及故意加入两处错误的副本）的校验，而不是真实的 AI 生成结果。

| 主界面（已加载 XSD 示例） | 校验通过 |
| --- | --- |
| **校验错误（位置 / 行号 / 信息）** | **未配置 API Key 时点击生成** |

## 界面截图

![主编辑器](assets/screenshot-main.png)

*主编辑器*

![校验](assets/screenshot-validation.png)

*校验*

![JSON Schema 模板](assets/screenshot-json-schema.png)

*编辑器中选中 JSON Schema 模板*

## 功能特性

- **两种 Schema**：JSON Schema（`jsonschema` 校验）与 XSD（`xmlschema` 校验），自动识别；XSD 可从全局元素中选择根元素。
- **生成 → 校验 → 修复循环**：每次生成都做校验，失败时把错误反馈给模型重试（默认最多 4 次）；进度通过 SSE 实时写入日志，可随时停止。
- **模型设置**：API Key（或环境变量 `DEEPSEEK_API_KEY`）、模型（`deepseek-chat` / `deepseek-reasoner`）、Base URL、Temperature、最大尝试次数，以及自由填写的生成要求。
- **编辑器**：Schema 与生成数据均使用 CodeMirror，支持语法高亮、Lint、括号匹配、XML 折叠；可打开 Schema 文件、格式化、手动修改后重新校验、下载。
- **校验报告**：通过 / 失败徽标，以及包含位置、行号、错误信息的错误表。
- **视图切换**：JSON 结果可切换为 JSON、YAML、TOML 显示。
- **内置示例**：Palantir 风格本体模型 XSD 与 Palantir 风格对象集合 JSON Schema，并附推荐生成要求。
- **命令行**：无界面生成，便于脚本和端到端检查。
- **安装包**：GitHub Actions 用 PyInstaller 构建 Windows（Inno Setup 安装程序）、macOS（`.dmg`）、Linux（`.deb`）。

## 运行环境

- Python ≥ 3.10，FastAPI + Uvicorn，httpx（以 JSON 模式调用 DeepSeek Chat Completions）
- jsonschema、xmlschema、PyYAML、tomli-w
- 前端：原生 HTML / CSS / JS + 内置 CodeMirror 5
- 桌面窗口：pywebview（可选依赖 `desktop`），PyInstaller 打包
- 开发工具：pytest、ruff、mypy（strict）

## 安装

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows：.venv\Scripts\activate

```

## 使用说明

--port 修改

## 配置

| 配置项 | 位置 | 默认值 |
| --- | --- | --- |
| API Key | 界面输入，或环境变量 `DEEPSEEK_API_KEY` | — |
| 模型 | 界面 / `--model` | `deepseek-chat` |
| Base URL | 界面 | `https://api.deepseek.com` |
| Temperature | 界面 / `--temperature` | `0.4` |
| 最大尝试次数 | 界面 / `--max-attempts` | `4` |
| Web 地址 / 端口 | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## 技术栈

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (DeepSeek chat completions in JSON mode)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front end: plain HTML / CSS / JS with vendored CodeMirror 5
- Desktop window: pywebview (optional extra desktop); packaging with PyInstaller
- Dev tools: pytest, ruff, mypy (strict)

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/schema-data-forge/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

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

