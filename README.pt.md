# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) Um editor de ambiente de trabalho que gera dados de exemplo JSON / XML a partir de **JSON Schema** e **XML Schema (XSD)** com um LLM (DeepSeek), e **valida cada resultado face ao esquema**.

**Última versão:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

Um editor de ambiente de trabalho que gera dados de exemplo JSON / XML a partir de **JSON Schema** e **XML Schema (XSD)** com um LLM (DeepSeek), e **valida cada resultado face ao esquema**. Se a saída do modelo falhar a validação, os erros voltam ao modelo e este tenta de novo, até um número definido de tentativas, até o documento passar. A IU é uma aplicação web FastAPI local mostrada numa janela nativa (pywebview) ou no navegador. A IU está em chinês.

## Capturas de ecrã

![Editor principal](assets/screenshot-main.png)

*Editor principal*

![Validação](assets/screenshot-validation.png)

*Validação*

![Modelo JSON Schema](assets/screenshot-json-schema.png)

*Modelo JSON Schema selecionado no editor*

## Funcionalidades

- **Dois tipos de esquema**: JSON Schema (validado com `jsonschema`) e XSD (validado com `xmlschema`), detetados automaticamente; no XSD escolhe o elemento raiz entre os elementos globais do esquema.
- **Ciclo gerar → validar → reparar**: cada tentativa é validada e as falhas são devolvidas como comentários (máximo predefinido de 4 tentativas). O progresso é transmitido para o registo através de eventos enviados pelo servidor, e pode interromper uma execução.
- **Definições do modelo**: chave de API (ou `DEEPSEEK_API_KEY`), modelo (`deepseek-chat` / `deepseek-reasoner`), URL de base, temperature, tentativas máximas, mais instruções de geração em texto livre.
- **Editores**: editores CodeMirror para o esquema e os dados gerados, com destaque de sintaxe, análise, correspondência de parênteses e dobragem de etiquetas XML; abrir um ficheiro de esquema, formatar, revalidar após edições manuais, transferir.
- **Relatório de validação**: um distintivo de aprovação/falha e uma tabela de erros com caminho, linha e mensagem.
- **Vistas**: mostrar a saída JSON como JSON, YAML ou TOML.
- **Exemplos incluídos**: um XSD de ontologia ao estilo Palantir e um JSON Schema de conjunto de objetos ao estilo Palantir, cada um com instruções sugeridas.
- **CLI sem interface** para scripts e verificações de ponta a ponta.
- **Instaladores**: compilações PyInstaller para Windows (instalador Inno Setup), macOS (`.dmg`) e Linux (`.deb`) através do GitHub Actions.

## Requisitos

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (compleções de conversa DeepSeek em modo JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-end: HTML / CSS / JS simples com CodeMirror 5 incluído
- Janela de ambiente de trabalho: pywebview (extra opcional `desktop`); empacotamento com PyInstaller
- Ferramentas de desenvolvimento: pytest, ruff, mypy (strict)

## Instalação

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## Utilização

```bash
pip install -e .
python -m schema_data_forge.web            # --host utilizável
```

## Configuração

| Definição | Onde | Predefinição |
| --- | --- | --- |
| Chave de API | Campo da IU, ou env `DEEPSEEK_API_KEY` | — |
| Modelo | IU / `--model` | `deepseek-chat` |
| URL base | IU | `https://api.deepseek.com` |
| Temperatura | IU / `--temperature` | `0.4` |
| Tentativas máximas | IU / `--max-attempts` | `4` |
| Anfitrião / porta web | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## Stack tecnológica

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (compleções de conversa DeepSeek em modo JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-end: HTML / CSS / JS simples com CodeMirror 5 incluído
- Janela de ambiente de trabalho: pywebview (ambiente de trabalho extra opcional); empacotamento com PyInstaller
- Ferramentas de desenvolvimento: pytest, ruff, mypy (strict)

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.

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

