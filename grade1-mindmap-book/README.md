# 초1 마인드맵 프롬프트북

초등 1학년 국어·수학·바른생활·슬기로운생활·즐거운생활을 `/mindmap` 8가지 스타일로 그리는 교사용 프롬프트북.

- 주소: https://moonflowergarden123-arch.github.io/lecture-board/grade1-mindmap-book/
- 구성: 9페이지(00 스타일 가이드 + 01~08 수업별)
- 로그인·비밀번호 화면 없음. 접속하면 00번이 바로 열립니다.

## 고치는 방법
`build.py` 안의 `PAGES`(제목·핵심 개념·프롬프트)와 `STYLES`를 고친 뒤 다시 빌드합니다.

```bash
python3 build.py   # index.html 새로 생성
```

스타일 미리보기 그림은 `pv_*()` 함수의 인라인 SVG이고, 00번 페이지의 작은 견본은 `sw_*()`입니다.
`fonts/`의 Paperlogy(woff) 4종은 `../sungsim-ai-kit/fonts/`에서 복사한 것입니다.

## 동작
- 왼쪽 목차(300px) / 모바일은 상단 목차 토글 + 하단 이전·다음
- `[프롬프트 복사]` → 제미나이·ChatGPT·클로드 알약 버튼으로 바로 열기
- 안드로이드에서는 제미나이 앱 intent로 열립니다.
