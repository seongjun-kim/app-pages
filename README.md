# app-pages

여러 앱의 공개 안내 페이지(개인정보처리방침·이용약관·지원)를 GitHub Pages 로 호스팅하는 공용 레포.

- 경로 규칙: `/<앱>/privacy/`, `/<앱>/terms/`, `/<앱>/support/`
- 원본 md 는 각 앱 레포(`docs/legal`)에 있고, `python3 build.py` 가 HTML 로 변환한다.
- 새 앱 추가: `build.py` 의 `APPS` 에 항목을 더하고 다시 빌드.
