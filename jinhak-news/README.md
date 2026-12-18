# 더콘텐츠스쿨 교육·진학뉴스 (jinhak-news)

초등부터 대학생, 부모의 공부와 따뜻한 일상까지 — 오현주 강사가 전하는 매일 아침 교육 신문. 더콘텐츠스쿨 진학연구소가 운영합니다.
공개 주소: https://moonflowergarden123-arch.github.io/lecture-board/jinhak-news/

## 코너 (7개 + 전체)

| 코너 | 담는 것 |
| --- | --- |
| `초등` | 초등 자녀의 문해·독서·생활 습관, 초등 학부모가 쓸 진로체험·체험학습 |
| `중등` | 중학교 학사일정, 자유학기·진로 탐색, 중·고교 평가(수행평가·서·논술형) |
| `고등` | 대입(수시·정시·2028 개편), 고교학점제, 고등 학부모가 오늘 확인할 것 |
| `대학생` | 장학금·청년 지원·대학 생활, 대학생 자녀를 둔 부모 |
| `부모도 공부한다` | 부모 자신의 공부·AI 활용·커리어·독서 |
| `따뜻한 일상` | 계절·건강·마음 돌봄·가족 대화 |
| `이달의 도서` | 그달의 집중 도서 소개와 학부모·교사용 적용 팁 |

기사마다 `category`에 위 코너 이름을 그대로 넣습니다. 새 코너를 늘리면 `index.html`의 `var CATS = [...]`도 함께 고칩니다.

## 파일

- `index.html` — 사이트 전체(디자인·검색·기사 읽기 화면). `articles.json`을 `fetch`로 읽고, 실패하면 페이지 안에 심어 둔 예비 사본을 씁니다. 기사 화면 위쪽에는 `[코너] · 입력 YYYY.MM.DD` 메타 바와 🖨️ 인쇄 · 글자 크기 `− 17 +` · `💬 기사 공유하기` / `🔗 링크 복사` 버튼이 있고, 인쇄(`@media print`)는 기사만 A4 흰 바탕·검은 글씨로 뽑습니다. 글자 크기(15~22px, 기본 17px)는 `localStorage`(`jinhak-news-font`)에 저장됩니다.
- `a/<slug>.html` — 기사 1건당 정적 페이지. `build.py`가 `article_template.html`과 `index.html`의 `<style>`로 만듭니다. 그 기사만의 `<title>`·`description`·OG 태그·JSON-LD(NewsArticle)가 들어가서 카카오톡 미리보기와 구글·네이버 개별 색인에 쓰입니다. 공유 버튼이 가리키는 주소도 이 페이지입니다.
- `article_template.html` — `a/<slug>.html`의 바탕 틀(`{{TITLE}}` 같은 자리표시자를 `build.py`가 채웁니다).
- `articles.json` — 기사 원본. 새 기사는 여기에만 추가하면 됩니다.
- `images/` — 기사 썸네일. 16:9, 1200×675, JPG(품질 88~90).
- `rss.xml` — 구독용. 기사 `<link>`·`<guid>`는 `a/<slug>.html` 주소입니다. `build.py`가 갱신합니다.
- `sitemap.xml` — 검색 등록용. 홈 + 기사 1건당 한 줄(`a/<slug>.html`). `build.py`가 갱신합니다.
- `robots.txt` — `build.py`가 갱신합니다. 검색 로봇은 도메인 최상위(`https://moonflowergarden123-arch.github.io/robots.txt`)의 파일만 읽으므로, 구글 서치 콘솔·네이버 서치어드바이저에는 `sitemap.xml` 주소를 직접 제출합니다.
- `build.py` — `articles.json` → `a/<slug>.html` 정적 기사 페이지 + `index.html` 예비 사본 + `og:image` 메타 + `rss.xml` + `sitemap.xml` + `robots.txt` 자동 갱신. articles.json에서 빠진 기사의 `a/<slug>.html`은 지웁니다.

## 기사 추가 방법 (매일 아침 6시 브리핑 뒤)

1. 썸네일을 만들어 `images/`에 넣습니다. 규격은 아래 ‘썸네일 규칙’을 따르세요.
2. `articles.json`의 `articles` 배열 맨 위에 새 항목을 넣습니다.

```json
{
  "slug": "english-slug-no-space",
  "order": 6,
  "featured": false,
  "category": "고등",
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

3. 맨 위 기사를 톱기사로 쓰려면 그 항목만 `"featured": true`로 두고 나머지는 `false`로 바꿉니다. `featured`를 아무 기사에도 두지 않으면 **가장 최근 기사**가 톱기사가 됩니다(매일 브리핑이 새 기사를 넣는 날은 이쪽이 안전합니다).
4. `python3 build.py`를 돌립니다. `a/<slug>.html` 정적 기사 페이지, `index.html` 안의 예비 사본(`fallback-data`), 톱기사 이미지 기반의 `og:image`·`og:image:alt`·`twitter:image`, `rss.xml`(기사별 `<link>`·`<guid>`·`<enclosure>`, 채널 `<image>`), `sitemap.xml`, `robots.txt`가 articles.json을 보고 함께 갱신됩니다.
5. 커밋·푸시 후 공개 주소에서 새 기사가 보이는지 확인합니다.

## `image`·`imageAlt` 필드

| 필드 | 값 | 설명 |
| --- | --- | --- |
| `image` | `./images/파일명.jpg` | 사이트 폴더 기준 상대 경로. 톱기사 카드·목록 카드·기사 화면에 쓰이고, 톱기사이면 `og:image`가 됩니다. |
| `imageAlt` | 한 문장 | 그림에 담긴 것을 설명합니다. 화면 낭독기와 검색에 쓰이므로 그림 속 글자를 읽어 주는 문장은 피합니다. |

- 이미지가 없는 기사도 됩니다. `image`를 넣지 않으면 카드와 기사 화면이 글만으로 나옵니다.
- 새 톱기사의 `image`를 바꾸면 `build.py`가 `og:image`도 그 기사 이미지로 맞춥니다. `index.html`의 `og:image`를 손으로 고칠 필요가 없습니다.

### 썸네일 규칙

- 16:9 가로, 1200×675, JPG(품질 88~90). 한 장 100KB 아래로 맞춥니다(모바일에서 5장이 한 번에 열리지 않도록).
- 더콘텐츠스쿨 두 가지 톤을 교차합니다. **V1 딥 다크 그린**(바탕 `#1C4330`, 글자 크림, 금색 테두리) / **V2 크림 아이보리**(바탕 `#FAF9F4`, 글자 딥 다크 그린, 금색 테두리).
- 제목은 `Pretendard ExtraBold`, 위아래 금색 괘선과 작은 표제(`2026년 12월 · 이달의 도서 ①`)를 함께 넣습니다. 카드 구성은 위 표제 · 굵은 제목 두 줄 · 아래 책 정보 한 줄, 모두 가운데 정렬입니다.
- 기사 제목과 카드 문구는 같은 말로 맞춥니다. 카드에 없는 숫자를 본문 첫 문단에만 두지 않습니다.

## 글꼴

- 제호·헤드라인·카드 제목·소제목·기사 제목: `Noto Serif KR`(600·700·900, Google Fonts)
- 본문·탭·표·버튼·메타: `Pretendard`(CDN), 없으면 `Noto Sans KR` → 시스템 고딕

## 규칙

- 쓰지 않는 낱말: `데이터`, `문해력` (오현주 소장 지시).
- 학생 실명·개인 연락처·사생활 동선은 넣지 않습니다. 공식 채널만 표시합니다.
- 확정되지 않은 계획은 '추진'으로 씁니다. 수치에는 발표 기관과 시점을 붙입니다.
- `index.html`에는 `noindex`를 넣지 않습니다(검색 노출).
