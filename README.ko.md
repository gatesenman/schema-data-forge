# Schema Data Forge

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](README.zh-CN.md) **JSON Schema**와 **XML Schema(XSD)**에서 LLM(DeepSeek)으로 JSON / XML 샘플 데이터를 생성하고, **모든 결과를 스키마에 대해 검증하는** 데스크톱 편집기입니다.

**최신 릴리스:** [v0.1.3](https://github.com/gatesenman/schema-data-forge/releases/tag/v0.1.3)

**English** | [简体中文](README.zh-CN.md)

**JSON Schema**와 **XML Schema(XSD)**에서 LLM(DeepSeek)으로 JSON / XML 샘플 데이터를 생성하고, **모든 결과를 스키마에 대해 검증하는** 데스크톱 편집기입니다. 모델 출력이 검증에 실패하면 검증 오류가 모델로 돌아가, 문서가 통과할 때까지 설정된 횟수만큼 다시 시도합니다. UI는 네이티브 창(pywebview) 또는 브라우저에 표시되는 로컬 FastAPI 웹 앱입니다. UI는 중국어입니다.

## 스크린샷

![기본 편집기](assets/screenshot-main.png)

*기본 편집기*

![검증](assets/screenshot-validation.png)

*검증*

![JSON Schema 템플릿](assets/screenshot-json-schema.png)

*편집기에서 JSON Schema 템플릿 선택*

## 기능

- **스키마 유형 두 가지**: JSON Schema(`jsonschema`로 검증)와 XSD(`xmlschema`로 검증). 자동 감지됩니다. XSD에서는 스키마의 전역 요소에서 루트 요소를 고릅니다.
- **생성 → 검증 → 복구 루프**: 각 시도가 검증되고, 실패는 피드백으로 되돌아갑니다(기본 최대 4회). 진행 상황은 서버 전송 이벤트로 로그에 흐르며, 실행을 중지할 수 있습니다.
- **모델 설정**: API 키(또는 `DEEPSEEK_API_KEY`), 모델(`deepseek-chat` / `deepseek-reasoner`), Base URL, temperature, 최대 시도 횟수, 그리고 자유 텍스트 생성 지침.
- **편집기**: 스키마와 생성된 데이터용 CodeMirror 편집기. 구문 강조, 린트, 괄호 짝 맞추기, XML 태그 접기. 스키마 파일 열기, 서식, 수동 편집 후 재검증, 다운로드.
- **검증 보고서**: 통과/실패 배지와 경로, 줄, 메시지가 있는 오류 표.
- **보기**: JSON 출력을 JSON, YAML 또는 TOML로 표시.
- **동봉 예제**: Palantir 스타일 온톨로지 XSD와 Palantir 스타일 객체 집합 JSON Schema. 각각에 권장 지침이 있습니다.
- 스크립트와 종단 간 확인을 위한 **헤드리스 CLI**.
- **설치 프로그램**: GitHub Actions를 통해 Windows(Inno Setup 설치 프로그램), macOS(`.dmg`), Linux(`.deb`)용 PyInstaller 빌드.

## 요구 사항

- Python ≥ 3.10, FastAPI + Uvicorn, httpx(JSON 모드의 DeepSeek 채팅 완성)
- jsonschema, xmlschema, PyYAML, tomli-w
- 프론트엔드: 포함된 CodeMirror 5가 있는 순수 HTML / CSS / JS
- 데스크톱 창: pywebview(선택 추가 `desktop`). 패키징은 PyInstaller
- 개발 도구: pytest, ruff, mypy(strict)

## 설치

```bash
git clone https://github.com/gatesenman/schema-data-forge.git
cd schema-data-forge
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate

```

## 사용 방법

```bash
pip install -e .
python -m schema_data_forge.web            # --host 사용 가능
```

## 구성

| 설정 | 위치 | 기본 |
| --- | --- | --- |
| API 키 | UI 필드, 또는 환경 변수 `DEEPSEEK_API_KEY` | — |
| 모델 | UI / `--model` | `deepseek-chat` |
| 기본 URL | UI | `https://api.deepseek.com` |
| Temperature | UI / `--temperature` | `0.4` |
| 최대 시도 | UI / `--max-attempts` | `4` |
| 웹 호스트 / 포트 | `python -m schema_data_forge.web --host --port` | `127.0.0.1` / `8765` |

## 기술 스택

- Python ≥ 3.10, FastAPI + Uvicorn, httpx(JSON 모드 DeepSeek chat completions)
- jsonschema, xmlschema, PyYAML, tomli-w
- 프론트엔드: 함께 제공하는 CodeMirror 5를 쓰는 일반 HTML / CSS / JS
- 데스크톱 창: pywebview(선택적 추가 데스크톱). 패키징은 PyInstaller
- 개발 도구: pytest, ruff, mypy(strict)

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.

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

