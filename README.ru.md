# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

**English** | [简体中文](README.zh-CN.md) Настольный редактор, который генерирует образцы JSON / XML из **JSON Schema** и **XML Schema (XSD)** с помощью LLM (DeepSeek) и **проверяет каждый результат по схеме**.

**Последний выпуск:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

Настольный редактор, который генерирует образцы JSON / XML из **JSON Schema** и **XML Schema (XSD)** с помощью LLM (DeepSeek) и **проверяет каждый результат по схеме**. Если вывод модели не проходит проверку, ошибки возвращаются модели, и она повторяет попытку — до заданного числа раз — пока документ не пройдёт. Интерфейс — локальное веб-приложение FastAPI в собственном окне (pywebview) или в браузере. Интерфейс на китайском.

## Снимки экрана

![Основной редактор](assets/screenshot-main.png)

*Основной редактор*

![Проверка](assets/screenshot-validation.png)

*Проверка*

![Шаблон JSON Schema](assets/screenshot-json-schema.png)

*В редакторе выбран шаблон JSON Schema*

## Возможности

- **Два типа схем**: JSON Schema (проверяется `jsonschema`) и XSD (проверяется `xmlschema`), определяются автоматически; для XSD вы выбираете корневой элемент из глобальных элементов схемы.
- **Цикл сгенерировать → проверить → исправить**: каждая попытка проверяется, а сбои возвращаются как отзыв (по умолчанию максимум 4 попытки). Ход работы потоком идёт в журнал через события, посланные сервером, и запуск можно остановить.
- **Настройки модели**: ключ API (или `DEEPSEEK_API_KEY`), модель (`deepseek-chat` / `deepseek-reasoner`), базовый URL, temperature, максимум попыток, плюс инструкции генерации свободным текстом.
- **Редакторы**: редакторы CodeMirror для схемы и сгенерированных данных, с подсветкой синтаксиса, проверкой, сопоставлением скобок и свёрткой тегов XML; открыть файл схемы, форматировать, повторно проверить после ручных правок, скачать.
- **Отчёт о проверке**: значок успех/сбой и таблица ошибок с путём, строкой и сообщением.
- **Виды**: показывать вывод JSON как JSON, YAML или TOML.
- **Входящие примеры**: XSD онтологии в духе Palantir и JSON Schema набора объектов в духе Palantir, у каждого есть предлагаемые инструкции.
- **Безграфическая CLI** для сценариев и сквозных проверок.
- **Установщики**: сборки PyInstaller для Windows (установщик Inno Setup), macOS (`.dmg`) и Linux (`.deb`) через GitHub Actions.

## Требования

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (дополнения чата DeepSeek в режиме JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Интерфейс: простой HTML / CSS / JS с входящим в поставку CodeMirror 5
- Окно рабочего стола: pywebview (необязательное дополнение `desktop`); упаковка через PyInstaller
- Инструменты разработки: pytest, ruff, mypy (strict)

## Установка

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## Использование

```bash
pip install -e .
python -m schema_data_forge.web            # можно указать --host
```

## Конфигурация

| Параметр | Где | По умолчанию |
| --- | --- | --- |
| Ключ API | Поле интерфейса или среда `DEEPSEEK_API_KEY` | — |
| Модель | Интерфейс / `--model` | `deepseek-chat` |
| Базовый URL | Интерфейс | `https://api.deepseek.com` |
| Температура | Интерфейс / `--temperature` | `0.4` |
| Макс. попыток | Интерфейс / `--max-attempts` | `4` |
| Веб-узел / порт | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## Технологии

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (завершения чата DeepSeek в режиме JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Интерфейс: простой HTML / CSS / JS с входящим в поставку CodeMirror 5
- Окно рабочего стола: pywebview (необязательный дополнительный рабочий стол); упаковка через PyInstaller
- Инструменты разработки: pytest, ruff, mypy (strict)

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

В этом репозитории нет файла LICENSE, поэтому лицензия не указана.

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

