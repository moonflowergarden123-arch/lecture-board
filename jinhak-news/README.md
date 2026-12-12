# 더콘텐츠스쿨 진학뉴스 (jinhak-news)

입시·진학·AI 공부의 친절한 안내 — 더콘텐츠스쿨 진학연구소 오현주 소장의 웹매거진.
공개 주소: https://moonflowergarden123-arch.github.io/lecture-board/jinhak-news/

## 파일

- `index.html` — 사이트 전체(디자인·검색·기사 읽기 화면). `articles.json`을 `fetch`로 읽고, 실패하면 페이지 안에 심어 둔 예비 사본을 씁니다.
- `articles.json` — 기사 원본. 새 기사는 여기에만 추가하면 됩니다.
- `rss.xml` — 구독용. 기사를 추가하면 함께 갱신해 주세요.

## 기사 추가 방법 (10:30 브리핑 뒤)

1. `articles.json`의 `articles` 배열 맨 위에 새 항목을 넣습니다.

```json
{
  "slug": "english-slug-no-space",
  "order": 6,
  "featured": false,
  "category": "입시·정책",
  "title": "제목",
  "dek": "한두 문장 요약",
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

2. 맨 위 기사를 톱기사로 쓰려면 그 항목만 `"featured": true`로 두고 나머지는 `false`로 바꿉니다.
3. `index.html` 안의 `<script type="application/json" id="fallback-data">` 부분은 예비 사본입니다. 기사를 여러 편 추가했다면 같은 JSON으로 바꿔 주면 오프라인에서도 최신 목록이 보입니다.
4. `rss.xml`에 같은 기사 항목을 추가하고 `lastBuildDate`를 고칩니다.
5. 커밋·푸시 후 공개 주소에서 새 기사가 보이는지 확인합니다.

## 규칙

- 쓰지 않는 낱말: `데이터`, `문해력` (오현주 소장 지시).
- 학생 실명·개인 연락처·사생활 동선은 넣지 않습니다. 공식 채널만 표시합니다.
- 확정되지 않은 계획은 '추진'으로 씁니다. 수치에는 발표 기관과 시점을 붙입니다.
- `index.html`에는 `noindex`를 넣지 않습니다(검색 노출).
