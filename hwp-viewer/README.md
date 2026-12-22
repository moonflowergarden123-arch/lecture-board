# 광고 없는 한글 뷰어 (hwp-viewer)

폰에서 광고 없이 한글 문서(.hwp · .hwpx)를 바로 열어 보는 웹앱(PWA). 문서는 서버로 보내지 않고 브라우저 안에서만 읽는다.

- 주소: https://moonflowergarden123-arch.github.io/lecture-board/hwp-viewer/
- 공개 검색 차단: `<meta name="robots" content="noindex, nofollow">`
- 홈 화면 추가: `manifest.webmanifest` + `sw.js`(오프라인 캐시) + `icons/`(192·512, maskable, apple-touch)

## 파일

| 파일 | 역할 |
| --- | --- |
| `index.html` | 화면 뼈대(첫 화면·문서 보기 화면) |
| `app.css` | 화이트 톤(`#FFFFFF` / `#0F172A` / `#2563EB`), 시스템 글꼴(`Apple SD Gothic Neo` · `Noto Sans KR` · `Malgun Gothic`) |
| `app.js` | .hwpx(ZIP+XML)·.hwp(OLE 이진) 읽기, 표 배치, 글자 크기·복사 |
| `vendor/` | JSZip 3.10.1, pako 2.1.0, cfb 1.2.2 (로컬 번들) |
| `icons/` | 앱 아이콘 PNG |
| `sw.js` | 오프라인 캐시(앱 껍데기) |

## 동작 메모

- 파일 형식은 확장자가 아니라 첫 바이트(서명)로 판별한다. `.hwpx` 확장자인 이진 `.hwp` 문서도 열린다.
- `.hwp`: `FileHeader` 서명 확인 → `BodyText/Section*` 압축 해제(pako) → 레코드(문단 0x42/0x43, 표 0x4d, 셀 0x48, 컨트롤 0x47) 해석. 본문·표 위주.
- `.hwpx`: `Contents/section*.xml`의 `hp:p` / `hp:tbl`(셀 병합 `cellSpan`)을 읽는다.
- 표는 열이 4개를 넘고 좁으면 최소 너비를 주어 가로 스크롤을 허용한다.

## 검수 기록 (2026-12-19)

- 실제 문서 25건(문서 폴더의 `.hwp`·`.hwpx` 표본) 로컬 서버 업로드 테스트: 글자가 있는 24건 모두 본문·표 렌더링, 그림만 있는 1건은 안내 문구 표시.
- 모바일 390×844 스크린샷: `downloads/hwp-viewer-2026-12-19/`

## v1.0.2 (2026-12-22)

- 웹 폰트 완전 제거(내장 woff2 5종 삭제, `@font-face`·`font-family` 정리) → 문서 본문은 기기의 기본 글꼴(`Apple SD Gothic Neo` · `Noto Sans KR` · `Malgun Gothic` · `system-ui`)로 표시
- `sw.js` 캐시 이름 `hwp-viewer-v3` 로 올려, 이미 설치한 브라우저가 예전 캐시의 폰트 파일을 버리도록 함
- 검수 스크린샷: `downloads/hwp-viewer-v102/`
