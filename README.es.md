# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) Un editor de escritorio que genera datos de ejemplo JSON / XML a partir de **JSON Schema** y **XML Schema (XSD)** con un LLM (DeepSeek), y **valida cada resultado frente al esquema**.

**Última versión:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

Un editor de escritorio que genera datos de ejemplo JSON / XML a partir de **JSON Schema** y **XML Schema (XSD)** con un LLM (DeepSeek), y **valida cada resultado frente al esquema**. Si la salida del modelo no pasa la validación, los errores vuelven al modelo y se reintenta, hasta un número fijado de intentos, hasta que el documento pase. La IU es una aplicación web FastAPI local mostrada en una ventana nativa (pywebview) o en el navegador. La IU está en chino.

## Capturas de pantalla

![Editor principal](assets/screenshot-main.png)

*Editor principal*

![Validación](assets/screenshot-validation.png)

*Validación*

![Plantilla JSON Schema](assets/screenshot-json-schema.png)

*Plantilla JSON Schema seleccionada en el editor*

## Funciones

- **Dos tipos de esquema**: JSON Schema (validado con `jsonschema`) y XSD (validado con `xmlschema`), detectados automáticamente; en XSD elige el elemento raíz entre los elementos globales del esquema.
- **Bucle generar → validar → reparar**: cada intento se valida y los fallos se devuelven como comentarios (máximo por defecto 4 intentos). El progreso se transmite al registro mediante eventos enviados por el servidor, y puede detener una ejecución.
- **Ajustes del modelo**: clave de API (o `DEEPSEEK_API_KEY`), modelo (`deepseek-chat` / `deepseek-reasoner`), URL base, temperature, intentos máximos, más instrucciones de generación en texto libre.
- **Editores**: editores CodeMirror para el esquema y los datos generados, con resaltado de sintaxis, análisis, coincidencia de corchetes y plegado de etiquetas XML; abrir un archivo de esquema, dar formato, volver a validar tras ediciones manuales, descargar.
- **Informe de validación**: una insignia de aprobado/fallo y una tabla de errores con ruta, línea y mensaje.
- **Vistas**: mostrar la salida JSON como JSON, YAML o TOML.
- **Ejemplos incluidos**: un XSD de ontología al estilo Palantir y un JSON Schema de conjunto de objetos al estilo Palantir, cada uno con instrucciones sugeridas.
- **CLI sin interfaz** para scripts y comprobaciones de extremo a extremo.
- **Instaladores**: compilaciones PyInstaller para Windows (instalador Inno Setup), macOS (`.dmg`) y Linux (`.deb`) a través de GitHub Actions.

## Requisitos

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (completaciones de chat DeepSeek en modo JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-end: HTML / CSS / JS sencillo con CodeMirror 5 incluido
- Ventana de escritorio: pywebview (extra opcional `desktop`); empaquetado con PyInstaller
- Herramientas de desarrollo: pytest, ruff, mypy (strict)

## Instalación

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## Uso

```bash
pip install -e .
python -m schema_data_forge.web            # se puede usar --host
```

## Configuración

| Ajuste | Dónde | Por defecto |
| --- | --- | --- |
| Clave de API | Campo de la IU, o env `DEEPSEEK_API_KEY` | — |
| Modelo | IU / `--model` | `deepseek-chat` |
| URL base | IU | `https://api.deepseek.com` |
| Temperatura | IU / `--temperature` | `0.4` |
| Intentos máximos | IU / `--max-attempts` | `4` |
| Anfitrión / puerto web | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## Stack tecnológico

- Python ≥ 3.10, FastAPI + Uvicorn, httpx (completaciones de chat DeepSeek en modo JSON)
- jsonschema, xmlschema, PyYAML, tomli-w
- Front-end: HTML / CSS / JS simple con CodeMirror 5 incluido
- Ventana de escritorio: pywebview (escritorio extra opcional); empaquetado con PyInstaller
- Herramientas de desarrollo: pytest, ruff, mypy (strict)

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.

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

