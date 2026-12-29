# 🔎 탐구보고서 근거·출처 점검기

더콘텐츠스쿨 진학연구소 · 오현주 강사

라이브 주소: https://moonflowergarden123-arch.github.io/lecture-board/source-check/
짝꿍 앱 1(수행평가 해부기): https://moonflowergarden123-arch.github.io/lecture-board/performance-eval/
짝꿍 앱 2(정기시험 해부기): https://moonflowergarden123-arch.github.io/lecture-board/regular-exam/

## 무엇인가

탐구보고서·수행평가·독후감 초안을 붙여넣으면 순수 JS 규칙 기반으로 **출처·인용 표시 / 단정·과장 표현 / AI 티·빈 문장 / 숫자·통계 원문 대조 목록 / AI 사용 사실 명시 문장**을 바로 점검해 주는 무료 단독 웹앱입니다.
외부 API·서버 없이 **브라우저 안에서만** 동작하고, 저장은 `localStorage`에만 합니다. API 키 0원.

이 도구는 자동 규칙 기반 사전 점검기이며, 학교 평가 결과나 표절·AI 사용 여부를 최종 판정하지 않습니다.

## 5개 탭

1. **왜 근거 점검인가** — 법률 AI ‘슈퍼로이어’의 ‘인용 적절성 자체 평가’ 구조를 탐구보고서에 옮기는 3줄 비유 · 신언서판(身·言·書·判)에서 ‘判(출처 검증과 내 선택)’ 강조 · 하는 것/하지 않는 것 · 3단계 사용법 · 짝꿍 앱 2종 바로가기
2. **내 보고서 점검기** — 붙여넣고 `점검 시작` → 5개 타일(출처·인용 표시 / 단정·과장 표현 / AI 티·빈 문장 / 숫자·통계 원문 대조 / AI 사용 사실 명시) · 색상 하이라이트(과장=빨강, 출처=초록, 숫자=파랑, 빈 문장=노랑) · 과장 표현별 바꿔 쓰기 팁 · 숫자·통계 원문 대조 체크리스트(localStorage 저장) · 샘플 2종(중학생 과학 탐구 / 고등학생 사회 탐구, 가상 예시) · 제목·본문·체크 자동 저장 · 초기화(2단계)
3. **공식 출처 도감** — 무료 공식 출처 22곳(분야 필터: 통계·수치 4 / 진로·진학 5 / 법령·정책 4 / 학술·도서 6 / 기록·백과 3) · 출처별 ‘언제 쓰면 좋은가’·‘인용 예시’·원문 링크 · 주의 출처 5종(블로그 요약·AI 답변·익명 커뮤니티·위키 단독·기사만 인용)
4. **AI 사용 명시·인용 문장 생성기** — 과제 종류(탐구보고서/발표자료/독후감) · AI 도구명(챗GPT/제미나이/클로드/기타) · 도움 받은 단계(4종 다중 선택) · 직접 확인·수정한 내용(4종 다중 선택 + 직접 입력) → 복붙용 문장 2줄 자동 생성 + [두 문장 복사] · 교육부 「교육분야 인공지능 윤리원칙(2026) 시안」(2026-12-16 발표) 방향 안내(시안·자율 규범임을 명시)
5. **A4 흑백 1쪽 점검표** — `@media print` 최적화 A4 1장: [제출 전 근거·출처 체크 7항목] · [내 보고서 핵심 숫자 원문 대조표] · [AI 사용 범위 기록칸] · [내 생각 3줄 확인] · 인쇄/PDF 저장 버튼. 2번 탭 점검 결과와 4번 탭 선택 내용이 자동으로 채워짐

## 공식 출처 링크 (2026-12-29 200 OK 확인)

분야 | 이름 | 주소
--- | --- | ---
통계·수치 | 국가통계포털(KOSIS) | https://kosis.kr/
통계·수치 | e-나라지표 | https://www.index.go.kr/
통계·수치 | 한국은행 경제통계시스템(ECOS) | https://ecos.bok.or.kr/
통계·수치 | 기상청 날씨누리 | https://www.weather.go.kr/
진로·진학 | 커리어넷 | https://www.career.go.kr/
진로·진학 | 대입정보포털 ‘어디가’ | https://www.adiga.kr/
진로·진학 | 대학알리미 | https://www.academyinfo.go.kr/
진로·진학 | 학교알리미 | https://www.schoolinfo.go.kr/
진로·진학 | 고용24 | https://www.work24.go.kr/
법령·정책 | 국가법령정보센터 | https://www.law.go.kr/
법령·정책 | 대한민국 정책브리핑 | https://www.korea.kr/
법령·정책 | 교육부 | https://www.moe.go.kr/
법령·정책 | 「교육분야 인공지능 윤리원칙(2026) 시안」 보도자료 | https://www.moe.go.kr/boardCnts/view.do?boardID=294&boardSeq=108103&lev=0&m=020402&page=1&s=moe&statusYN=W
학술·도서 | RISS 학술연구정보서비스 | https://www.riss.kr/
학술·도서 | KCI 한국학술지인용색인 | https://www.kci.go.kr/
학술·도서 | 국립중앙도서관 | https://www.nl.go.kr/
학술·도서 | 표준국어대사전 | https://stdict.korean.go.kr/
학술·도서 | arXiv | https://arxiv.org/
학술·도서 | 에듀넷 | https://www.edunet.net/
기록·백과 | 한국민족문화대백과사전 | https://encykorea.aks.ac.kr/
기록·백과 | 국가기록원 | https://www.archives.go.kr/
기록·백과 | 특허정보넷 키프리스 | https://www.kipris.or.kr/

## 파일

- `index.html` — 앱 전체 단일 파일(외부 스크립트 0, 인라인 `<script>` 1개)
- `fonts/` — Paperlogy woff2 5종(로컬 참조)

## 금지어·개인정보

계획서의 금지어 2종(`데이터`, `문해력`)은 HTML 텍스트·title·meta·JS 문자열 전체에서 0건입니다(grep 검증 완료). 학생 실명·사생활·가족·유료 유도·외부 추적 스크립트 0건. 붙여넣은 글은 서버로 전송하지 않고 `localStorage`에만 저장합니다.
