# 더콘텐츠스쿨 진학뉴스 (jinhak-news)

학부모·선생님을 위한 입시·진학·AI 공부의 친절한 안내 — 더콘텐츠스쿨 진학연구소 오현주 소장의 웹매거진.
공개 주소: https://moonflowergarden123-arch.github.io/lecture-board/jinhak-news/

## 파일

- `index.html` — 사이트 전체(디자인·검색·기사 읽기 화면). `articles.json`을 `fetch`로 읽고, 실패하면 페이지 안에 심어 둔 예비 사본을 씁니다.
- `articles.json` — 기사 원본. 새 기사는 여기에만 추가하면 됩니다.
- `images/` — 기사 썸네일. 16:9, 1200×675, JPG(품질 88 안팎).
- `rss.xml` — 구독용. 기사를 추가하면 함께 갱신해 주세요.
- `build.py` — `articles.json` → `index.html` 예비 사본 + `og:image` 메타 + `rss.xml` 자동 갱신.

## 기사 추가 방법 (10:30 브리핑 뒤)

1. 썸네일을 만들어 `images/`에 넣습니다. 규격은 아래 ‘썸네일 규칙’을 따르세요.
2. `articles.json`의 `articles` 배열 맨 위에 새 항목을 넣습니다.

```json
{
  "slug": "english-slug-no-space",
  "order": 6,
  "featured": false,
  "category": "입시·정책",
  "title": "제목",
  "dek": "한두 문장 요약",
  "image": "./images/english-slug.jpg",
  "imageAlt": "그림을 설명하는 한 문장 — 기사 핵심",
  "published": "2026-12-13",
  "source": "출처 기관·보도",
  "sources": [{ "title": "자료명", "publisher": "기관", "date": "2026-12-13", "url": "https://..." }],
  "oneLine": "오현주 소장의 한마디",
  "blocks": [
    { "t": "p", "x": "본문 문단" },
    { "t": "h2", "x": "소제목" },
    { "t": "quote", "x": "인용" },
    { "t": "list", "items": ["항목1", "항목2"] },
    { "t": "list", "ordered": true, "items": ["순서1", "순서2"] },
    { "t": "table", "head": ["칸1","칸2"], "rows": [["값1","값2"]] },
    { "t": "note", "x": "안내 문구" }
  ]
}
```

3. 맨 위 기사를 톱기사로 쓰려면 그 항목만 `"featured": true`로 두고 나머지는 `false`로 바꿉니다.
4. `python3 build.py`를 돌립니다. `index.html` 안의 예비 사본(`fallback-data`), 톱기사 이미지 기반의 `og:image`·`og:image:alt`·`twitter:image`, `rss.xml`(기사별 `<enclosure>`, 채널 `<image>`)이 articles.json을 보고 함께 갱신됩니다.
5. 커밋·푸시 후 공개 주소에서 새 기사가 보이는지 확인합니다.

## `image`·`imageAlt` 필드

| 필드 | 값 | 설명 |
| --- | --- | --- |
| `image` | `./images/파일명.jpg` | 사이트 폴더 기준 상대 경로. 톱기사 카드·목록 카드·기사 화면에 쓰이고, 톱기사이면 `og:image`가 됩니다. |
| `imageAlt` | 한 문장 | 그림에 담긴 것을 설명합니다. 화면 낭독기와 검색에 쓰이므로 그림 속 글자를 읽어 주는 문장은 피합니다. |

- 이미지가 없는 기사도 됩니다. `image`를 넣지 않으면 카드와 기사 화면이 글만으로 나옵니다.
- 새 톱기사의 `image`를 바꾸면 `build.py`가 `og:image`도 그 기사 이미지로 맞춥니다. `index.html`의 `og:image`를 손으로 고칠 필요가 없습니다.

### 썸네일 규칙

- 16:9 가로, 1200×675, JPG(품질 88 안팎). 한 장 100KB 아래로 맞춥니다(모바일에서 5장이 한 번에 열리지 않도록).
- 흰 바탕 · 짙은 남색(`#1E3A8A`) · 파랑(`#2563EB`)만 씁니다. 사이트의 화이트 톤과 맞춥니다.
- **그림 안에 글자를 넣지 않습니다.** 한글 글자가 깨져 나오면 신뢰를 잃습니다. 사물과 도형으로만 뜻을 전합니다.
- 사진보다 납작한 일러스트(플랫 벡터)가 카드가 작아져도 잘 읽힙니다.

## 글꼴

- 제호·헤드라인·카드 제목·소제목·기사 제목: `Noto Serif KR`(600·700·900, Google Fonts)
- 본문·탭·표·버튼·메타: `Pretendard`(CDN), 없으면 `Noto Sans KR` → 시스템 고딕

## 규칙

- 쓰지 않는 낱말: `데이터`, `문해력` (오현주 소장 지시).
- 학생 실명·개인 연락처·사생활 동선은 넣지 않습니다. 공식 채널만 표시합니다.
- 확정되지 않은 계획은 '추진'으로 씁니다. 수치에는 발표 기관과 시점을 붙입니다.
- `index.html`에는 `noindex`를 넣지 않습니다(검색 노출).
