#!/usr/bin/env python3
"""articles.json → index.html(v2 신문 1면풍) + 기사별 정적 페이지(a/<slug>.html) + rss.xml + sitemap.xml + robots.txt 재생성.

사용법:  python3 build.py
기사를 articles.json에 추가한 뒤 이 스크립트를 돌리고 커밋하면 됩니다.

- index.html : v2 신문 1면풍 첫 화면을 articles.json에서 통째로 다시 만든다.
                1면(최신 발행일 기준 톱기사 1 + 서브 2 + 단신 3 + 이달의 도서 + 오늘의 한 줄)
                → 오늘의 밑줄(고정 3문장) → 학부모 검색 트렌드 TOP 5(샘플 데이터)
                → 이번 달 교육·진학 한 권(최신 6건 플립 뷰어) → 최신 기사 아카이브(전체) → 특강·연수 문의
                디자인 원본: handoffs/🔤-신문-v2-페이퍼로지-폰트-적용/build_v2.py
                (제호만 Noto Serif KR 700, 나머지 전부 Paperlogy / 유튜브 메뉴·섹션 없음 — 복원용 주석만 유지)
- a/<slug>.html : 기사마다 하나씩 만드는 검색·미리보기(OG)용 정적 페이지.
                  스타일은 article.css(v2 전환 전 index.html의 <style> 원문)를 그대로 쓴다.
                  <title>·description·og:title·og:description·og:image·og:url 이 그 기사 것으로 들어간다.
- og:image / og:image:alt / twitter:image 는 1면 톱기사(최신 발행일 첫 기사)의 image
- rss.xml의 기사별 <link>·<guid>·<enclosure>와 채널 <image>를 같은 주소·이미지로 갱신
- sitemap.xml(홈 + 기사별 a/<slug>.html 주소)·robots.txt를 articles.json 기준으로 갱신
"""
import json, re, html, pathlib, urllib.parse
from datetime import datetime, timedelta, timezone

HERE = pathlib.Path(__file__).resolve().parent
BASE = "https://moonflowergarden123-arch.github.io/lecture-board/jinhak-news/"

# 특강·연수 문의 — 구글 폼(간편) + 미리 채워진 이메일 양식
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSc_EGhKHAl9lHvODwXUucBhqoiWJ67ch9hPIJSM4hdPcBXrzA/viewform"
INQUIRY_SUBJECT = "[특강·연수 문의] 기관명 / 희망 일정"
INQUIRY_BODY = "\r\n".join([
    "안녕하세요, 더콘텐츠스쿨 진학연구소(오현주 소장) 특강·연수 문의드립니다.",
    "",
    "1. 기관(학교)명: ",
    "2. 담당자 성함 / 연락처: ",
    "3. 희망 일시 / 시간: ",
    "4. 대상 / 예상 인원: ",
    "5. 원하는 강의 주제: ",
    "6. 강의 방식 (오프라인 / 온라인 / 협의): ",
    "7. 예산(강사료) 및 요청사항: ",
])
MAILTO_URL = "mailto:dkcyber4@naver.com?" + urllib.parse.urlencode(
    {"subject": INQUIRY_SUBJECT, "body": INQUIRY_BODY}, quote_via=urllib.parse.quote
)
KST = timezone(timedelta(hours=9))

data = json.loads((HERE / "articles.json").read_text(encoding="utf-8"))
site = data.get("site", {})
arts = data.get("articles", [])
SITE_NAME = site.get("name") or "더콘텐츠스쿨 교육·진학뉴스"


def esc(x):
    return html.escape(str("" if x is None else x), quote=True)


def image_url(a):
    """articles.json의 image(상대경로) → 공개 주소."""
    img = (a or {}).get("image")
    if not img:
        return None
    return BASE + img.lstrip("./")


def image_bytes(a):
    img = (a or {}).get("image")
    if not img:
        return 0
    p = HERE / img.lstrip("./")
    return p.stat().st_size if p.is_file() else 0


def article_url(slug):
    return BASE + "a/" + slug + ".html"


# ---------------------------------------------------------------- 0) 기사별 정적 페이지 a/<slug>.html
def dot_date(iso):
    p = str(iso or "").split("-")
    return f"{p[0]}.{p[1]}.{p[2]}" if len(p) >= 3 else str(iso or "")


def strip_html(x):
    s = re.sub(r"<br\s*/?>", " ", str(x or ""), flags=re.I)
    return re.sub(r"<[^>]+>", " ", s)


def plain(a):
    t = (a.get("title") or "") + " " + (a.get("dek") or "") + " "
    for b in a.get("blocks") or []:
        if b.get("x"):
            t += strip_html(b["x"]) + " "
        if b.get("items"):
            t += " ".join(strip_html(i) for i in b["items"]) + " "
        if b.get("rows"):
            t += " ".join(" ".join(strip_html(c) for c in r) for r in b["rows"]) + " "
        if b.get("head"):
            t += " ".join(str(h) for h in b["head"]) + " "
    return re.sub(r"\s+", " ", t)


def minutes(a):
    n = len(re.sub(r"\s", "", plain(a)))
    return max(2, int(n / 430 + 0.5))


def block_html(b):
    """index.html의 blockHTML(b)와 같은 마크업. 본문 조각(b.x)은 기사 원고의 인라인 HTML을 그대로 쓴다."""
    t = b.get("t")
    if t == "h2":
        return "<h2>" + str(b.get("x", "")) + "</h2>"
    if t == "quote":
        return "<blockquote>" + str(b.get("x", "")) + "</blockquote>"
    if t == "list":
        tag = "ol" if b.get("ordered") else "ul"
        return "<" + tag + ">" + "".join("<li>" + str(i) + "</li>" for i in b.get("items") or []) + "</" + tag + ">"
    if t == "table":
        heads = "".join("<th>" + str(h) + "</th>" for h in b.get("head") or [])
        rows = "".join(
            "<tr>" + "".join("<td>" + str(c) + "</td>" for c in r) + "</tr>" for r in b.get("rows") or []
        )
        return '<div class="tblwrap"><table><thead><tr>' + heads + "</tr></thead><tbody>" + rows + "</tbody></table></div>"
    if t == "note":
        return '<div class="note">' + str(b.get("x", "")) + "</div>"
    return "<p>" + str(b.get("x", "")) + "</p>"


def sources_html(a):
    ss = a.get("sources") or []
    if not ss:
        return ""
    lis = []
    for s in ss:
        li = esc(s.get("title", "")) + ", " + esc(s.get("publisher", "")) + ", " + esc(s.get("date", ""))
        if s.get("url"):
            li += ', <a href="' + esc(s["url"]) + '" target="_blank" rel="noopener">' + esc(s["url"]) + "</a>"
        lis.append("<li>" + li + "</li>")
    return '<section class="src"><h3>출처</h3><ol>' + "".join(lis) + "</ol></section>"


def story_html(a, slug):
    """index.html 기사 화면(openArticle)과 같은 마크업. 이미지 경로만 a/ 폴더 기준 ../ 로 바꾼다."""
    img = a.get("image")
    img_src = ("../" + img.lstrip("./")) if img else None
    title = a.get("title", "")
    fig = (
        '<figure class="story-fig"><img src="' + esc(img_src) + '" alt="' + esc(a.get("imageAlt") or title) +
        '" width="1200" height="675"></figure>'
        if img_src else ""
    )
    return (
        '<article class="story" id="story" data-slug="' + esc(slug) + '" data-title="' + esc(title) +
        '" data-dek="' + esc(a.get("dek", "")) + '">'
        '<h1>' + esc(title) + '</h1>'
        '<p class="story-dek">' + esc(a.get("dek", "")) + '</p>'
        '<div class="story-byline"><span class="ava" aria-hidden="true">오</span><b>오현주 소장</b><span class="sep">·</span><span>더콘텐츠스쿨</span></div>'
        '<div class="story-bar">'
        '<div class="story-meta"><b class="cat">[' + esc(a.get("category", "")) + ']</b><span class="sep">·</span><span>입력 ' + dot_date(a.get("published")) + '</span></div>'
        '<div class="story-tools" role="group" aria-label="기사 도구">'
        '<button class="tool" type="button" id="printBtn" title="인쇄 (A4)" aria-label="기사 인쇄"><span aria-hidden="true">🖨️</span><span class="tl">인쇄</span></button>'
        '<span class="fsgroup" role="group" aria-label="본문 글자 크기">'
        '<button class="tool sq" type="button" id="fsDown" title="글자 작게" aria-label="글자 작게">−</button>'
        '<button class="tool fsval" type="button" id="fsVal" title="누르면 기본 크기로" aria-label="기본 글자 크기로 되돌리기">17</button>'
        '<button class="tool sq" type="button" id="fsUp" title="글자 크게" aria-label="글자 크게">+</button>'
        '</span>'
        '</div>'
        '</div>'
        '<p class="story-source">출처 · ' + esc(a.get("source") or "더콘텐츠스쿨 진학연구소") + ' · 읽는 시간 ' + str(minutes(a)) + '분</p>'
        '<div class="share-row">'
        '<button class="share-main" type="button" id="shareMain"><span aria-hidden="true">💬</span> 기사 공유하기</button>'
        '<button class="share-copy" type="button" id="copyShare"><span aria-hidden="true">🔗</span> 링크 복사</button>'
        '</div>'
        + fig +
        '<div class="body">' + "".join(block_html(b) for b in (a.get("blocks") or [])) + '</div>'
        '<aside class="oneline"><div class="h">오현주 소장의 한마디</div><p>' + esc(a.get("oneLine", "")).replace("\n", "<br>") + '</p></aside>'
        + sources_html(a) +
        '<div class="act"><button class="btn primary" type="button" id="copyBottom">기사 링크 복사</button>'
        '<a class="btn" href="../index.html">목록으로</a></div>'
        '<div class="banner">'
        '<div class="bt"><b>더콘텐츠스쿨 진학연구소</b>입시·진학·AI 교육, 매일 아침 6시 브리핑으로 정리합니다.'
        '<span class="bt-sub">학교·기관 진학·AI 특강 및 교사 연수 문의 — 오현주 소장 · dkcyber4@naver.com</span></div>'
        '<div class="bl">'
        '<a class="inq-form" href="' + esc(FORM_URL) + '" target="_blank" rel="noopener">특강·연수 문의 (간편 폼)</a>'
        '<a class="inq-mail" href="' + esc(MAILTO_URL) + '">이메일로 문의</a>'
        '<a href="https://www.instagram.com/momteachers_official/" target="_blank" rel="noopener">인스타그램</a>'
        '<a href="https://blog.naver.com/momteachers_official" target="_blank" rel="noopener">네이버 블로그</a>'
        '</div>'
        '</div>'
        '</article>'
    )


INDEX_TEMPLATE = r'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
__HEAD_META__
<style>
/* 페이퍼로지체(Paperlogy) — 제호(명조 700)를 뺀 모든 글자에 사용 */
@font-face{font-family:'Paperlogy';src:url('https://fastly.jsdelivr.net/gh/projectnoonnu/2408-3@1.0/Paperlogy-4Regular.woff2') format('woff2');font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('https://fastly.jsdelivr.net/gh/projectnoonnu/2408-3@1.0/Paperlogy-5Medium.woff2') format('woff2');font-weight:500;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('https://fastly.jsdelivr.net/gh/projectnoonnu/2408-3@1.0/Paperlogy-6SemiBold.woff2') format('woff2');font-weight:600;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('https://fastly.jsdelivr.net/gh/projectnoonnu/2408-3@1.0/Paperlogy-7Bold.woff2') format('woff2');font-weight:700;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('https://fastly.jsdelivr.net/gh/projectnoonnu/2408-3@1.0/Paperlogy-8ExtraBold.woff2') format('woff2');font-weight:800;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('https://fastly.jsdelivr.net/gh/projectnoonnu/2408-3@1.0/Paperlogy-9Black.woff2') format('woff2');font-weight:900;font-style:normal;font-display:swap}
:root{
  --paper:#FFFFFF; --ink:#1C1917; --ink2:#44403C; --ink3:#78716C; --ink4:#A8A29E;
  --hair:#E7E5E4; --hair2:#D6D3D1;
  --orange:#EA580C; --orange-d:#C2410C; --tint:#FFF7ED; --cream:#FFFBF5;
  --serif:'Noto Serif KR','Nanum Myeongjo',serif;
  --sans:'Paperlogy','Pretendard Variable',Pretendard,-apple-system,BlinkMacSystemFont,'Apple SD Gothic Neo','Noto Sans KR',sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.62;word-break:keep-all;overflow-wrap:anywhere;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
img{max-width:100%;display:block}
a{color:inherit}
h1,h2,h3,p,figure,blockquote,ul{margin:0}
button{font-family:inherit;cursor:pointer}
.wrap{max-width:1200px;margin:0 auto;padding:0 28px}
.cat{display:inline-block;font-family:var(--sans);font-size:12px;font-weight:800;letter-spacing:.05em;color:var(--orange);line-height:1.2}
.cat::before{content:"";display:inline-block;width:5px;height:5px;background:var(--orange);margin-right:5px;vertical-align:2px}
.hair{border:0;border-top:1px solid var(--hair);margin:14px 0}

/* ============ 상단 검은 티커 바 ============ */
.topbar{background:var(--ink);color:#D6D3D1}
.topbar-in{display:flex;align-items:center;justify-content:space-between;gap:16px;height:34px;font-size:12.5px;letter-spacing:.01em}
.ticker{display:flex;align-items:center;gap:9px;min-width:0;white-space:nowrap;overflow:hidden}
.live{display:inline-flex;align-items:center;gap:5px;color:#fff;font-weight:800;letter-spacing:.1em;font-size:11px}
.live i{width:6px;height:6px;background:var(--orange);display:inline-block}
.ticker b{color:#fff;font-weight:700}
.ticker .sep{color:#57534E;font-style:normal}
.topbar-cta{color:#FDBA74;text-decoration:none;font-weight:700;white-space:nowrap}
.topbar-cta:hover{color:#fff}

/* ============ 제호(Masthead) ============ */
.masthead{padding-top:12px}
.mh-meta{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:12.5px;color:var(--ink2);padding-bottom:8px;letter-spacing:.01em}
.mh-meta .dot{margin:0 6px;color:var(--ink4)}
.mh-meta .issue{font-weight:700;color:var(--ink)}
.rule-double{height:5px}
.rule-double.top{border-top:1px solid var(--ink);border-bottom:3px solid var(--ink)}
.rule-double.bot{border-top:3px solid var(--ink);border-bottom:1px solid var(--ink)}
.nameplate{font-family:var(--serif);font-weight:700;font-size:clamp(30px,4.7vw,60px);line-height:1.14;letter-spacing:-.01em;text-align:center;margin:0;padding:12px 0 10px;color:var(--ink)}
.nameplate .np-dot{color:var(--orange)}

/* ============ 메뉴바 ============ */
.menu{border-bottom:1px solid var(--ink)}
.menu-in{display:flex;justify-content:center;align-items:stretch;height:40px;overflow-x:auto;scrollbar-width:none}
.menu-in::-webkit-scrollbar{display:none}
.menu a{display:inline-flex;align-items:center;padding:0 16px;font-size:14px;font-weight:600;color:var(--ink);text-decoration:none;white-space:nowrap;border-left:1px solid var(--hair)}
.menu a:first-child{border-left:0}
.menu a:hover{color:var(--orange-d)}
.menu a.is-top{font-weight:800}

/* ============ 섹션 공통 ============ */
.sec{margin-top:34px}
.sec-head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;border-top:2px solid var(--ink);border-bottom:1px solid var(--ink);padding:9px 0 8px;margin-bottom:16px}
.sec-kicker{display:block;font-size:11.5px;font-weight:800;letter-spacing:.14em;color:var(--orange);text-transform:uppercase;line-height:1.3}
.sec-title{font-family:var(--sans);font-weight:900;font-size:clamp(22px,2.3vw,30px);letter-spacing:-.025em;line-height:1.22}
.sec-lead{font-size:13px;color:var(--ink3);line-height:1.5;text-align:right;max-width:460px}

/* ============ 1면 ============ */
.front{margin-top:0}
.front-bar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:8px 0 7px;border-bottom:1px solid var(--ink)}
.front-bar-l{display:flex;align-items:baseline;gap:10px}
.front-bar-l .sec-kicker{display:inline-block}
.front-bar-l .sec-title{font-size:20px}
.front-note{font-size:12px;color:var(--ink3);white-space:nowrap}
.front-grid{display:grid;grid-template-columns:minmax(0,1.9fr) minmax(0,1fr)}

.lead{padding:16px 28px 20px 0;min-width:0}
.lead-media{display:block;border:1px solid var(--ink)}
.lead-media img{width:100%;aspect-ratio:2.28/1;object-fit:cover;object-position:center top}
.lead-kicker{display:flex;align-items:center;gap:10px;margin-top:8px}
.lead-flag{display:inline-block;background:var(--orange);color:#fff;font-size:11px;font-weight:800;letter-spacing:.06em;padding:2px 7px;line-height:1.5;white-space:nowrap}
.lead-date{margin-left:auto;font-size:12px;color:var(--ink4)}
.lead-title{font-family:var(--sans);font-weight:900;font-size:clamp(26px,2.75vw,37px);line-height:1.24;letter-spacing:-.03em;margin-top:6px}
.lead-title a{text-decoration:none}
.lead-title a:hover{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
.lead-dek{margin-top:8px;font-size:15.5px;line-height:1.6;color:var(--ink2);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.lead-byline{margin-top:6px;font-size:12px;color:var(--ink3);display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px}
.lead-more a{color:var(--orange-d);font-weight:700;text-decoration:none}
.lead-more a:hover{text-decoration:underline}

.front-side{border-left:1px solid var(--hair);padding:16px 0 20px 26px;min-width:0;display:flex;flex-direction:column}
.sub{display:flex;gap:13px;align-items:flex-start}
.sub-thumb{flex:0 0 124px;display:block;border:1px solid var(--hair2);overflow:hidden}
.sub-thumb img{width:100%;aspect-ratio:3/2;object-fit:cover}
.sub-body{min-width:0}
.sub-meta{display:flex;align-items:center;gap:8px;font-size:11.5px;color:var(--ink4);line-height:1.4}
.sub-meta .cat{font-size:11.5px}
.sub-tag{color:var(--orange-d);font-weight:700}
.sub-title{font-family:var(--sans);font-weight:800;font-size:19px;line-height:1.36;letter-spacing:-.02em;margin-top:5px}
.sub-title a{text-decoration:none}
.sub-title a:hover{text-decoration:underline;text-underline-offset:3px}
.sub-dek{margin-top:5px;font-size:12.5px;line-height:1.55;color:var(--ink3);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}

.side-duo{border-top:1px solid var(--ink);margin-top:16px;padding-top:0}
.duo-row{padding:11px 0 12px;border-bottom:1px solid var(--hair)}
.duo-row:last-child{border-bottom:0;padding-bottom:0}
.duo-label{display:inline-block;font-size:11px;font-weight:800;letter-spacing:.08em;color:#fff;background:var(--ink);padding:1px 6px;line-height:1.6;margin-bottom:6px}
.duo-book{font-family:var(--sans);font-weight:800;font-size:16px;letter-spacing:-.02em;text-decoration:none;margin-right:6px}
.duo-book:hover{text-decoration:underline}
.duo-sub{display:block;margin-top:2px;font-size:12.5px;color:var(--ink3)}
.duo-quote{font-family:var(--sans);font-weight:600;font-size:15.5px;line-height:1.55;letter-spacing:-.015em;color:var(--ink);border-left:3px solid var(--orange);padding-left:10px}
.brief-list{list-style:none;padding:0;display:flex;flex-direction:column;gap:5px}
.brief-list a{display:flex;gap:8px;align-items:baseline;text-decoration:none;font-size:13px;line-height:1.45;color:var(--ink2)}
.brief-list .cat{font-size:11px;flex:0 0 58px}
.brief-list a:hover span{text-decoration:underline}

/* ============ 오늘의 밑줄 (스크랩 코너) ============ */
.quote-box{border:1px solid var(--ink);border-left:6px solid var(--orange);background:var(--cream)}
.quote-head{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;padding:16px 24px 14px;border-bottom:1px solid var(--hair2);flex-wrap:wrap}
.quote-title{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap}
.quote-title h2{font-family:var(--sans);font-weight:900;font-size:clamp(24px,2.5vw,32px);letter-spacing:-.03em;line-height:1.2}
.quote-title .quote-sub{font-size:13.5px;font-weight:700;color:var(--orange-d);letter-spacing:-.01em}
.qtabs{display:flex;gap:0;border:1px solid var(--ink);background:#fff}
.qtabs button{border:0;border-left:1px solid var(--ink);background:transparent;padding:8px 15px;font-size:13.5px;font-weight:700;color:var(--ink2);line-height:1.3;white-space:nowrap}
.qtabs button:first-child{border-left:0}
.qtabs button.is-on{background:var(--ink);color:#fff}
.qtabs button:hover:not(.is-on){color:var(--orange-d)}

.quote-body{padding:20px 24px 20px 28px;position:relative}
.q-mark{font-family:var(--sans);font-weight:900;font-size:64px;line-height:.7;color:var(--orange);height:30px}
.q-text{font-family:var(--sans);font-weight:800;font-size:clamp(24px,2.75vw,36px);line-height:1.42;letter-spacing:-.025em;color:var(--ink);outline:none}
.q-by{margin-top:12px;font-size:13px;color:var(--ink3);letter-spacing:.01em}
.q-note{margin-top:12px;font-size:15px;line-height:1.62;color:var(--ink2);max-width:820px}
.q-actions{display:flex;align-items:center;flex-wrap:wrap;gap:10px;margin-top:16px}
.q-btn{display:inline-flex;align-items:center;gap:6px;border:1px solid var(--ink);background:#fff;color:var(--ink);padding:9px 16px;font-size:13.5px;font-weight:700;line-height:1.2;white-space:nowrap}
.q-btn:hover{background:var(--tint)}
.q-btn.is-primary{background:var(--orange);border-color:var(--orange);color:#fff}
.q-btn.is-primary:hover{background:var(--orange-d);border-color:var(--orange-d)}
.q-btn.is-saved{background:var(--ink);border-color:var(--ink);color:#fff}
.q-msg{font-size:12.5px;color:var(--orange-d);font-weight:700;min-height:18px}
.q-count{font-size:12.5px;color:var(--ink3)}
.q-nav{margin-left:auto;display:flex;align-items:center;gap:0;border:1px solid var(--ink);background:#fff}
.q-nav button{border:0;background:transparent;width:34px;height:34px;font-size:15px;line-height:1;color:var(--ink)}
.q-nav button:hover{background:var(--tint);color:var(--orange-d)}
.q-nav .q-page{padding:0 10px;font-size:12.5px;font-weight:700;color:var(--ink2);border-left:1px solid var(--hair);border-right:1px solid var(--hair);line-height:34px}

/* ============ 검색 트렌드 ============ */
.notice{display:flex;align-items:center;flex-wrap:wrap;gap:6px 10px;border:1px solid var(--hair2);background:var(--cream);padding:8px 12px;font-size:12.5px;color:var(--ink2);line-height:1.5;margin-bottom:12px}
.pill{display:inline-block;border:1px solid var(--ink);padding:1px 7px;font-size:11.5px;font-weight:800;line-height:1.6;background:#fff;white-space:nowrap}
.pill-solid{background:var(--orange);border-color:var(--orange);color:#fff}
.trend-grid{display:grid;grid-template-columns:minmax(0,1.85fr) minmax(0,1fr);border:1px solid var(--ink);background:#fff}
.chart-card{padding:14px 18px 10px;min-width:0}
.chart-top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;margin-bottom:4px}
.legend{display:flex;flex-wrap:wrap;gap:5px 14px;font-size:12.5px;color:var(--ink2);font-weight:600}
.legend span{display:inline-flex;align-items:center;gap:6px;white-space:nowrap}
.legend i{width:14px;height:3px;display:inline-block}
.tabs{display:flex;border:1px solid var(--ink)}
.tabs .tab{border:0;border-left:1px solid var(--ink);background:#fff;padding:5px 12px;font-size:12.5px;font-weight:800;color:var(--ink2);line-height:1.4}
.tabs .tab:first-child{border-left:0}
.tabs .tab.is-on{background:var(--ink);color:#fff}
.chart-box{width:100%}
.chart-foot{margin-top:6px;font-size:11.5px;color:var(--ink4);line-height:1.5;border-top:1px solid var(--hair);padding-top:7px}
.rank-table{border-left:1px solid var(--ink);display:flex;flex-direction:column}
.rank-cap{display:flex;justify-content:space-between;align-items:center;background:var(--ink);color:#fff;padding:7px 14px;font-size:11.5px;font-weight:800;letter-spacing:.08em}
.rank-cap .rank-cap-r{color:#FDBA74}
.rank-row{display:flex;align-items:center;gap:12px;padding:12px 14px;border-bottom:1px solid var(--hair);flex:1}
.rank-row:last-child{border-bottom:0}
.rank-no{font-family:var(--sans);font-weight:900;font-size:27px;line-height:1;letter-spacing:-.02em;width:40px;color:var(--ink);flex:0 0 40px;white-space:nowrap}
.rank-row:first-of-type .rank-no{color:var(--orange)}
.rank-main{flex:1;min-width:0}
.rank-name{font-family:var(--sans);font-weight:800;font-size:18px;line-height:1.25;letter-spacing:-.02em}
.rank-bar{height:3px;background:var(--hair);margin-top:6px;position:relative}
.rank-bar i{position:absolute;left:0;top:0;bottom:0;display:block}
.rank-val{text-align:right;white-space:nowrap}
.rank-val span{display:block;font-size:11px;color:var(--ink4);line-height:1.3}
.rank-val b{font-family:var(--sans);font-size:21px;font-weight:900;line-height:1.2}
.rank-delta{font-size:12px;font-weight:800;white-space:nowrap;flex:0 0 74px;text-align:right}
.rank-delta.is-up{color:var(--orange-d)}
.rank-delta.is-down{color:#3F6212}
.rank-delta span{font-weight:600;color:var(--ink3)}

/* ============ 플립 매거진 ============ */
.flip{border:1px solid var(--ink);background:#fff}
.flip-spread{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.08fr);transition:opacity .12s linear;position:relative}
.flip.is-fading .flip-spread{opacity:.25}
.flip-media{position:relative;border-right:1px solid var(--ink);background:var(--cream);display:flex;align-items:center;justify-content:center;padding:18px;min-height:340px}
.flip-media img{width:100%;aspect-ratio:16/9;object-fit:cover;border:1px solid var(--hair2)}
.flip-folio{position:absolute;left:18px;top:10px;font-size:11px;font-weight:800;letter-spacing:.14em;color:var(--ink3)}
.flip-body{padding:20px 26px 18px;min-width:0;display:flex;flex-direction:column}
.flip-meta{display:flex;align-items:center;gap:9px;flex-wrap:wrap;font-size:12px;color:var(--ink3)}
.flip-tag{display:inline-block;background:var(--orange);color:#fff;font-size:11px;font-weight:800;letter-spacing:.06em;padding:2px 7px;line-height:1.5}
.flip-tag.is-sub{background:var(--ink)}
.chip{display:inline-block;border:1px solid var(--ink);padding:0 6px;font-size:11.5px;font-weight:700;line-height:1.6}
.flip-title{font-family:var(--sans);font-weight:900;font-size:clamp(21px,2.05vw,28px);line-height:1.3;letter-spacing:-.025em;margin-top:10px}
.flip-dek{margin-top:9px;font-size:14px;color:var(--ink2);line-height:1.6;display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden}
.flip-points{list-style:none;padding:0;margin-top:12px;border-top:1px solid var(--ink);padding-top:10px;display:flex;flex-direction:column;gap:5px}
.flip-points li{position:relative;padding-left:14px;font-size:13px;line-height:1.5;color:var(--ink2)}
.flip-points li::before{content:"";position:absolute;left:0;top:8px;width:5px;height:5px;background:var(--orange)}
.flip-quote{margin-top:12px;border-left:3px solid var(--orange);padding-left:10px;font-family:var(--sans);font-weight:700;font-size:14.5px;line-height:1.55;letter-spacing:-.01em;color:var(--ink)}
.flip-source{margin-top:12px;font-size:11.5px;color:var(--ink4);line-height:1.45}
.flip-link{margin-top:auto;padding-top:10px;font-size:13px;font-weight:800;color:var(--orange-d);text-decoration:none;align-self:flex-start}
.flip-link:hover{text-decoration:underline}
.flip-bar{display:flex;align-items:center;justify-content:center;gap:14px;border-top:1px solid var(--ink);padding:10px 14px;background:var(--cream)}
.flip-btn{width:38px;height:36px;border:1px solid var(--ink);background:#fff;font-size:16px;font-weight:800;color:var(--ink);line-height:1}
.flip-btn:hover{background:var(--ink);color:#fff}
.flip-page{font-size:13px;font-weight:800;letter-spacing:.06em;min-width:52px;text-align:center}
.flip-dots{display:flex;gap:5px}
.flip-dots button{width:16px;height:4px;padding:0;border:0;background:var(--hair2)}
.flip-dots button.is-on{background:var(--orange)}
.hint{font-size:12px;color:var(--ink3);white-space:nowrap}
kbd{display:inline-block;border:1px solid var(--hair2);border-bottom-width:2px;background:#fff;padding:0 5px;font-family:var(--sans);font-size:11px;font-weight:700;margin:0 1px}

/* ============ 아카이브 ============ */
.arc-tools{display:flex;align-items:stretch;gap:12px;flex-wrap:wrap}
.arc-search{display:flex;align-items:center;gap:8px;border:1px solid var(--ink);padding:0 12px;height:42px;flex:1 1 300px;min-width:0;background:#fff}
.arc-search svg{width:17px;height:17px;flex:0 0 17px;color:var(--ink3)}
.arc-search input{border:0;outline:none;width:100%;font-family:inherit;font-size:14px;color:var(--ink);background:transparent}
.arc-chips{display:flex;flex-wrap:wrap;gap:0;border:1px solid var(--ink)}
.chipbtn{border:0;border-left:1px solid var(--ink);background:#fff;padding:0 12px;height:40px;font-size:13px;font-weight:700;color:var(--ink2);white-space:nowrap}
.chipbtn:first-child{border-left:0}
.chipbtn.is-on{background:var(--ink);color:#fff}
.chipbtn:hover:not(.is-on){color:var(--orange-d)}
.arc-count{margin-top:10px;font-size:12.5px;color:var(--ink3)}
.arc-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:28px;margin-top:4px}
.acard{display:block;text-decoration:none;border-top:2px solid var(--ink);padding:12px 0 20px;min-width:0}
.acard-img{overflow:hidden;border:1px solid var(--hair)}
.acard-img img{width:100%;aspect-ratio:16/9;object-fit:cover}
.acard-meta{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-top:9px;font-size:11.5px;color:var(--ink4)}
.acard-title{font-family:var(--sans);font-weight:800;font-size:19px;line-height:1.38;letter-spacing:-.02em;margin-top:4px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.acard:hover .acard-title{text-decoration:underline;text-underline-offset:3px}
.acard-dek{margin-top:6px;font-size:13px;line-height:1.55;color:var(--ink3);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.arc-empty{padding:28px 0;font-size:14px;color:var(--ink3);grid-column:1/-1}
.arc-more-wrap{margin-top:18px;text-align:center}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:6px;border-radius:0;padding:11px 20px;font-size:14px;font-weight:800;line-height:1.2;text-decoration:none;border:1px solid var(--ink);background:#fff;color:var(--ink);white-space:nowrap}
.btn:hover{background:var(--ink);color:#fff}
.btn-orange{background:var(--orange);border-color:var(--orange);color:#fff}
.btn-orange:hover{background:var(--orange-d);border-color:var(--orange-d)}

/* ============ 특강·연수 문의 ============ */
.contact{display:flex;justify-content:space-between;align-items:center;gap:24px;border:1px solid var(--ink);border-left:6px solid var(--orange);background:var(--tint);padding:22px 26px;flex-wrap:wrap}
.contact-title{font-family:var(--sans);font-weight:900;font-size:clamp(21px,2.1vw,27px);letter-spacing:-.025em;line-height:1.3;margin-top:4px}
.contact-desc{margin-top:7px;font-size:14px;color:var(--ink2);line-height:1.6;max-width:560px}
.contact-who{margin-top:9px;font-size:12.5px;color:var(--ink3)}
.contact-who a{color:var(--orange-d);font-weight:700}
.contact-btns{display:flex;gap:0;flex-wrap:wrap}
.contact-btns .btn{border-left-width:0}
.contact-btns .btn:first-child{border-left-width:1px}

/* ============ 푸터 ============ */
.foot{border-top:1px solid var(--ink);margin-top:36px;padding:16px 0 26px}
.foot-row{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;align-items:flex-start}
.foot-brand{font-family:var(--sans);font-weight:900;font-size:17px;letter-spacing:-.02em}
.foot-meta{margin-top:4px;font-size:12px;color:var(--ink3)}
.foot-links{display:flex;gap:16px;flex-wrap:wrap;font-size:12.5px;font-weight:700}
.foot-links a{text-decoration:none;color:var(--ink2)}
.foot-links a:hover{color:var(--orange-d);text-decoration:underline}
.foot-note{margin-top:12px;padding-top:10px;border-top:1px solid var(--hair);font-size:11.5px;color:var(--ink4)}

/* ============ 반응형 ============ */
@media (max-width: 980px){
  .front-grid{grid-template-columns:minmax(0,1fr)}
  .lead{padding:16px 0 18px}
  .front-side{border-left:0;border-top:1px solid var(--ink);padding:16px 0 18px}
  .trend-grid{grid-template-columns:minmax(0,1fr)}
  .rank-table{border-left:0;border-top:1px solid var(--ink)}
  .flip-spread{grid-template-columns:minmax(0,1fr)}
  .flip-media{border-right:0;border-bottom:1px solid var(--ink);min-height:0}
  .arc-grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .sec-head{flex-direction:column;align-items:flex-start;gap:6px}
  .sec-lead{text-align:left;max-width:none}
}
@media (max-width: 640px){
  .wrap{padding:0 16px}
  .mh-meta{font-size:11px;gap:6px}
  .mh-meta .mh-right{display:none}
  .menu-in{justify-content:flex-start;height:38px}
  .menu a{padding:0 12px;font-size:13px}
  .tk-opt{display:none}
  .topbar-in{gap:8px}
  .ticker{font-size:11px;gap:5px}
  .live{font-size:10px}
  .topbar-cta{font-size:11px}
  .topbar-cta span{display:none}
  .front-note{display:none}
  .lead-media img{aspect-ratio:16/9}
  .lead-title{font-size:25px;margin-top:7px}
  .lead-dek{font-size:14.5px;-webkit-line-clamp:3}
  .lead-byline{font-size:11.5px}
  .sub{gap:11px}
  .sub-thumb{flex:0 0 108px}
  .sub-title{font-size:17px}
  .sub-dek{display:none}
  .brief-list a{font-size:12.5px}
  .brief-list .cat{flex:0 0 52px}
  .quote-head{padding:14px 14px 12px;gap:10px}
  .qtabs{width:100%;overflow-x:auto}
  .qtabs button{flex:1 0 auto;padding:8px 10px;font-size:12.5px}
  .quote-body{padding:16px 14px 16px 16px}
  .q-text{font-size:23px}
  .q-note{font-size:14px}
  .q-nav{margin-left:0}
  .chart-card{padding:12px 10px 8px}
  .rank-row{padding:10px 12px;gap:9px}
  .rank-no{font-size:22px;width:33px;flex-basis:33px}
  .rank-name{font-size:16px}
  .rank-val b{font-size:18px}
  .rank-delta{flex-basis:62px;font-size:11px}
  .flip-media{padding:12px}
  .flip-folio{display:none}
  .flip-body{padding:16px 14px 14px}
  .flip-title{font-size:21px}
  .flip-points li{font-size:12.5px}
  .flip-bar{gap:8px;padding:9px 8px;flex-wrap:wrap}
  .hint{display:none}
  .arc-grid{grid-template-columns:minmax(0,1fr);column-gap:0}
  .acard{padding-bottom:16px}
  .arc-chips{overflow-x:auto;flex-wrap:nowrap;max-width:100%}
  .contact{padding:18px 16px}
  .contact-btns{width:100%}
  .contact-btns .btn{flex:1 1 auto}
  .foot-row{flex-direction:column}
}
</style>
</head>
<body>

<!-- ============ 상단: LIVE 티커 + 제호 + 메뉴 ============ -->
<header class="np-head">
  <div class="topbar">
    <div class="wrap topbar-in">
      <p class="ticker" aria-label="오늘의 뉴스 요약">
        __TICKER__
      </p>
      <a class="topbar-cta" href="#contact">특강·연수 문의 <span aria-hidden="true">→</span></a>
    </div>
  </div>

  <div class="wrap masthead">
    <div class="mh-meta">
      <p class="mh-date">__MAST_DATE__</p>
      <p class="mh-right">오현주 소장 · 무료 조간 브리핑</p>
    </div>
    <div class="rule-double top" aria-hidden="true"></div>
    <h1 class="nameplate">더콘텐츠스쿨 교육<span class="np-dot">·</span>진학뉴스</h1>
    <div class="rule-double bot" aria-hidden="true"></div>
  </div>

  <nav class="menu" aria-label="지면 메뉴">
    <div class="wrap menu-in">
      <a class="is-top" href="#front">1면 뉴스</a>
      <a href="#quote">오늘의 밑줄</a>
      <a href="#archive" data-jump-cat="초등">초등</a>
      <a href="#archive" data-jump-cat="중등">중등</a>
      <a href="#archive" data-jump-cat="고등">고등</a>
      <a href="#archive" data-jump-cat="대학생">대학생</a>
      <a href="#archive" data-jump-cat="부모도 공부한다">부모도 공부한다</a>
      <a href="#archive" data-jump-cat="해외 AI·교육">해외 AI·교육</a>
      <a href="#trend">검색 트렌드</a>
      <a href="#magazine">매거진</a>
      <!-- 유튜브 메뉴는 대표님 요청으로 뺐습니다. 링크가 생기면 <a href="#youtube">유튜브</a> 한 줄만 복원하세요. -->
    </div>
  </nav>
</header>

<main>
__FRONT_HTML__

<!-- ============ 오늘의 밑줄 · 엄마의 숨 고르기 (스크랩 코너) ============ -->
<section class="wrap sec" id="quote">
  <div class="quote-box" aria-label="오늘의 밑줄 · 엄마의 숨 고르기">
    <div class="quote-head">
      <div class="quote-title">
        <h2>오늘의 밑줄</h2>
        <span class="quote-sub">엄마의 숨 고르기</span>
      </div>
      <div class="qtabs" id="qTabs" role="tablist" aria-label="오늘의 밑줄 주제"></div>
    </div>
    <div class="quote-body">
      <p class="q-mark" aria-hidden="true">“</p>
      <blockquote class="q-text" id="qText" tabindex="-1" aria-live="polite"></blockquote>
      <p class="q-by" id="qBy"></p>
      <p class="q-note" id="qNote"></p>
      <div class="q-actions">
        <button type="button" class="q-btn is-primary" id="qCopy">문장 복사</button>
        <button type="button" class="q-btn" id="qSave" aria-pressed="false">스크랩 저장</button>
        <span class="q-msg" id="qMsg" role="status" aria-live="polite"></span>
        <span class="q-count" id="qCount"></span>
        <div class="q-nav">
          <button type="button" id="qPrev" aria-label="이전 문장">←</button>
          <span class="q-page" id="qPage">1 / 3</span>
          <button type="button" id="qNext" aria-label="다음 문장">→</button>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- ============ 학부모 검색 트렌드 TOP 5 ============ -->
<section class="wrap sec" id="trend">
  <div class="sec-head">
    <div>
      <span class="sec-kicker">Search Trend</span>
      <h2 class="sec-title">학부모 검색 트렌드 TOP 5</h2>
    </div>
    <p class="sec-lead">학부모가 이번 달 가장 많이 찾아본 교육 키워드 5개를 꺾은선으로 보여 드립니다. 네이버 데이터랩 검색어 트렌드와 연결할 예정입니다.</p>
  </div>

  <div class="notice" role="note">
    <span class="pill pill-solid">샘플 시안 데이터</span>
    <span>네이버 데이터랩 API 연동 예정 · 지금 보이는 수치는 디자인 확인용 예시이며 실제 검색량이 아닙니다.</span>
    <span class="pill">진행 중인 달 제외</span>
    <span>진행 중인 달은 순위·전월비 계산에서 제외합니다.</span>
  </div>

  <div class="trend-grid">
    <div class="chart-card">
      <div class="chart-top">
        <div class="legend" id="trendLegend" aria-label="범례"></div>
        <div class="tabs" role="tablist" aria-label="기간 선택">
          <button type="button" class="tab" data-range="3" role="tab" aria-selected="false">3M</button>
          <button type="button" class="tab is-on" data-range="6" role="tab" aria-selected="true">6M</button>
          <button type="button" class="tab" data-range="12" role="tab" aria-selected="false">12M</button>
        </div>
      </div>
      <div class="chart-box" id="trendChart"></div>
      <p class="chart-foot">* <b>12월</b>은 진행 중인 달이라 순위·전월비 계산에서 제외했고, 순위는 <b>11월</b> 기준입니다. · 샘플 시안 데이터 (네이버 데이터랩 API 연동 예정)</p>
    </div>
    <div class="rank-table">
      <p class="rank-cap"><span>11월 순위</span><span class="rank-cap-r">지수 · 전월비</span></p>
      <div id="rankGrid" style="display:flex;flex-direction:column;flex:1"></div>
    </div>
  </div>
</section>

<!-- ============ 이번 달 교육·진학 한 권 (플립 매거진) ============ -->
<section class="wrap sec" id="magazine">
  <div class="sec-head">
    <div>
      <span class="sec-kicker">Monthly Magazine</span>
      <h2 class="sec-title">이번 달 교육·진학 한 권</h2>
    </div>
    <p class="sec-lead">오늘의 3선부터 이번 달 최신 기사까지, 책장을 넘기듯 좌우로 넘겨 보세요. <span class="hint">키보드 <kbd>←</kbd> <kbd>→</kbd></span></p>
  </div>

  <div class="flip" id="flip" aria-roledescription="캐러셀" aria-label="이번 달 교육·진학 한 권">
    <div class="flip-spread" id="flipSpread">
      <figure class="flip-media">
        <span class="flip-folio">THE MONTHLY</span>
        <img id="flipImg" src="" alt="">
      </figure>
      <div class="flip-body">
        <p class="flip-meta"><span class="flip-tag" id="flipTag"></span><span class="chip" id="flipCat"></span><span id="flipDate"></span></p>
        <h3 class="flip-title" id="flipTitle"></h3>
        <p class="flip-dek" id="flipDek"></p>
        <ul class="flip-points" id="flipPoints" aria-label="핵심 요약"></ul>
        <blockquote class="flip-quote" id="flipQuote"></blockquote>
        <p class="flip-source" id="flipSource"></p>
        <a class="flip-link" id="flipLink" href="#" target="_blank" rel="noopener">기사 전문 읽기 →</a>
      </div>
    </div>
    <div class="flip-bar">
      <button type="button" class="flip-btn" id="flipPrev" aria-label="이전 기사">←</button>
      <span class="flip-page" id="flipPage" aria-live="polite">1 / 6</span>
      <div class="flip-dots" id="flipDots"></div>
      <button type="button" class="flip-btn" id="flipNext" aria-label="다음 기사">→</button>
      <span class="hint">모바일은 좌우로 밀어 보세요</span>
    </div>
  </div>
</section>

<!-- 유튜브 섹션은 대표님 요청으로 뺐습니다(추후 링크 업데이트 예정).
     다시 넣을 때는 이 자리에 <section class="wrap sec" id="youtube"> 를 두고,
     아래 ⑤ 유튜브 스크립트 블록의 주석을 풀면 됩니다. -->

<!-- ============ 최신 기사 아카이브 ============ -->
<section class="wrap sec" id="archive">
  <div class="sec-head">
    <div>
      <span class="sec-kicker">Archive</span>
      <h2 class="sec-title">최신 기사 아카이브</h2>
    </div>
    <p class="sec-lead">__ARCH_LEAD__</p>
  </div>
  <div class="arc-tools">
    <label class="arc-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"></circle><path d="M20 20l-3.6-3.6"></path></svg>
      <input id="arcSearch" type="search" placeholder="제목·내용으로 기사 찾기 (예: 2028, 내신, AI)" aria-label="기사 검색" autocomplete="off">
    </label>
    <div class="arc-chips" id="arcChips" role="tablist" aria-label="코너 필터"></div>
  </div>
  <p class="arc-count" id="arcCount" aria-live="polite"></p>
  <div class="arc-grid" id="arcGrid"></div>
  <div class="arc-more-wrap"><button type="button" class="btn" id="arcMore">기사 더 보기</button></div>
</section>

<!-- ============ 특강·연수 문의 ============ -->
<section class="wrap sec" id="contact">
  <div class="contact">
    <div>
      <span class="sec-kicker">Contact</span>
      <h2 class="contact-title">학교·기관 특강 및 교사 연수 문의</h2>
      <p class="contact-desc">학부모 교육, 교사 연수, 진로진학·AI 특강으로 학교와 기관을 찾아갑니다. 일정과 주제는 편하게 문의해 주세요.</p>
      <p class="contact-who">더콘텐츠스쿨 진학연구소 오현주 소장 · <a href="mailto:__CONTACT_EMAIL__">__CONTACT_EMAIL__</a></p>
    </div>
    <div class="contact-btns">
      <a class="btn btn-orange" href="__FORM_URL__" target="_blank" rel="noopener">특강·연수 문의 (간편 폼) ↗</a>
      <a class="btn" href="__MAILTO_URL__">이메일로 문의하기</a>
    </div>
  </div>
</section>
</main>

<footer class="foot">
  <div class="wrap foot-row">
    <div>
      <p class="foot-brand">더콘텐츠스쿨 교육·진학뉴스</p>
      <p class="foot-meta">발행 더콘텐츠스쿨 진학연구소 · 편집 오현주 소장 · 매일 오전 6시 무료 공개</p>
    </div>
    <div class="foot-links">
      <a href="#archive">기사 아카이브</a>
      <a href="#contact">특강·연수 문의</a>
      <a href="https://www.instagram.com/momteachers_official/" target="_blank" rel="noopener">인스타그램 ↗</a>
      <a href="https://blog.naver.com/momteachers_official" target="_blank" rel="noopener">네이버 블로그 ↗</a>
      <a href="rss.xml">RSS</a>
    </div>
  </div>
  <div class="wrap foot-note">더콘텐츠스쿨 진학연구소 · 편집 오현주 소장 · 검색 트렌드는 샘플 데이터이며 데이터랩 연동 예정입니다. · 오늘의 밑줄 스크랩은 이 기기의 브라우저에만 저장됩니다.</div>
</footer>

<script>
(function(){
  'use strict';

  var FLIP = __FLIP_JSON__;
  var ARTICLES = __ARTICLES_JSON__;
  var QUOTES = __QUOTES_JSON__;

  function esc(s){
    return String(s == null ? '' : s).replace(/[&<>"']/g, function(c){
      return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];
    });
  }

  /* ================= ② 오늘의 밑줄 (스크랩 코너) ================= */
  var SCRAP_KEY = 'jinhak_v2_scraps_v1';
  var qIdx = 0;
  var qTabs = document.getElementById('qTabs');
  var qText = document.getElementById('qText');
  var qBy = document.getElementById('qBy');
  var qNote = document.getElementById('qNote');
  var qPage = document.getElementById('qPage');
  var qCopy = document.getElementById('qCopy');
  var qSave = document.getElementById('qSave');
  var qMsg = document.getElementById('qMsg');
  var qCount = document.getElementById('qCount');
  var copyTimer = null, msgTimer = null;

  function loadScraps(){
    try { var v = JSON.parse(localStorage.getItem(SCRAP_KEY) || '[]'); return Array.isArray(v) ? v : []; }
    catch(e){ return []; }
  }
  function storeScraps(a){
    try { localStorage.setItem(SCRAP_KEY, JSON.stringify(a)); return true; } catch(e){ return false; }
  }
  var scraps = loadScraps();

  function flashMsg(t){
    qMsg.textContent = t;
    if (msgTimer) clearTimeout(msgTimer);
    msgTimer = setTimeout(function(){ qMsg.textContent = ''; }, 2400);
  }

  qTabs.innerHTML = QUOTES.map(function(q, i){
    return '<button type="button" role="tab" data-k="' + i + '" aria-selected="' + (i === 0) + '" class="' + (i === 0 ? 'is-on' : '') + '">' + esc(q.tab) + '</button>';
  }).join('');

  function paintQuote(){
    var q = QUOTES[qIdx];
    qText.textContent = q.quote;
    qBy.textContent = '— ' + q.by;
    qNote.textContent = q.note;
    qPage.textContent = (qIdx + 1) + ' / ' + QUOTES.length;
    Array.prototype.forEach.call(qTabs.children, function(b, i){
      var on = i === qIdx;
      b.classList.toggle('is-on', on);
      b.setAttribute('aria-selected', on ? 'true' : 'false');
    });
    renderSaveState();
    qCopy.textContent = '문장 복사';
    qCopy.classList.remove('is-saved');
    qMsg.textContent = '';
  }

  function renderSaveState(){
    var q = QUOTES[qIdx];
    var saved = scraps.indexOf(q.id) !== -1;
    qSave.textContent = saved ? '스크랩됨 ✓' : '스크랩 저장';
    qSave.classList.toggle('is-saved', saved);
    qSave.setAttribute('aria-pressed', saved ? 'true' : 'false');
    qCount.textContent = scraps.length ? '내 스크랩 ' + scraps.length + '개 · 이 기기에 보관' : '';
  }

  function setQuote(i){
    qIdx = ((i % QUOTES.length) + QUOTES.length) % QUOTES.length;
    paintQuote();
  }

  qTabs.addEventListener('click', function(e){
    var b = e.target.closest('button[data-k]');
    if (!b) return;
    setQuote(parseInt(b.getAttribute('data-k'), 10));
  });
  document.getElementById('qPrev').addEventListener('click', function(){ setQuote(qIdx - 1); });
  document.getElementById('qNext').addEventListener('click', function(){ setQuote(qIdx + 1); });

  function fallbackCopy(t, cb){
    var ta = document.createElement('textarea');
    ta.value = t; ta.setAttribute('readonly', '');
    ta.style.position = 'fixed'; ta.style.top = '-1000px'; ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch(e){ ok = false; }
    document.body.removeChild(ta);
    cb(ok);
  }
  function copyText(t, cb){
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(t).then(function(){ cb(true); }, function(){ fallbackCopy(t, cb); });
    } else {
      fallbackCopy(t, cb);
    }
  }

  qCopy.addEventListener('click', function(){
    var q = QUOTES[qIdx];
    var text = '“' + q.quote + '” — ' + q.by;
    copyText(text, function(ok){
      if (ok) {
        qCopy.textContent = '복사됐어요 ✓';
        qCopy.classList.add('is-saved');
        flashMsg('문장을 클립보드에 담았어요. 붙여넣어 보세요.');
      } else {
        flashMsg('복사가 막혀 있어요. 문장을 길게 눌러 직접 복사해 주세요.');
      }
      if (copyTimer) clearTimeout(copyTimer);
      copyTimer = setTimeout(function(){
        qCopy.textContent = '문장 복사';
        qCopy.classList.remove('is-saved');
      }, 1800);
    });
  });

  qSave.addEventListener('click', function(){
    var q = QUOTES[qIdx];
    var i = scraps.indexOf(q.id);
    if (i === -1) {
      scraps.push(q.id);
      if (storeScraps(scraps)) flashMsg('스크랩에 담았어요. 다음에 다시 열어도 남아 있어요.');
      else flashMsg('이 브라우저에서는 저장이 막혀 있어요.');
    } else {
      scraps.splice(i, 1);
      storeScraps(scraps);
      flashMsg('스크랩에서 뺐어요.');
    }
    renderSaveState();
  });

  // 오늘의 밑줄 좌우 스와이프
  var qBox = document.querySelector('.quote-box');
  var qtsX = 0, qtsY = 0, qtouching = false;
  qBox.addEventListener('touchstart', function(e){
    var t = e.touches[0]; qtsX = t.clientX; qtsY = t.clientY; qtouching = true;
  }, { passive: true });
  qBox.addEventListener('touchend', function(e){
    if (!qtouching) return;
    qtouching = false;
    var t = e.changedTouches[0];
    var dx = t.clientX - qtsX, dy = t.clientY - qtsY;
    if (Math.abs(dx) > 42 && Math.abs(dx) > Math.abs(dy) * 1.4) setQuote(qIdx + (dx < 0 ? 1 : -1));
  }, { passive: true });

  /* ================= ③ 학부모 검색 트렌드 (샘플 시안 데이터) ================= */
  var TREND = {
    months: ['1월','2월','3월','4월','5월','6월','7월','8월','9월','10월','11월','12월'],
    basis: 10,  // 순위·전월비 기준 = 11월
    cur: 11,    // 진행 중인 달 = 12월 (순위·전월비 계산에서 제외)
    series: [
      {name:'정시',      color:'#EA580C', values:[74,72,76,70,66,68,74,80,88,90,96,100]},
      {name:'2028 내신', color:'#1C1917', values:[42,44,47,50,54,57,62,68,74,78,86,93]},
      {name:'고교학점제', color:'#FB923C', values:[58,60,62,64,62,65,68,72,76,82,84,86]},
      {name:'AI 공부법', color:'#7C2D12', values:[46,49,52,55,54,58,62,65,68,72,76,82]},
      {name:'엄마표영어', color:'#A8A29E', values:[64,66,65,67,68,66,70,71,73,75,73,72]}
    ]
  };
  var currentRange = 6;
  var chartEl = document.getElementById('trendChart');

  function ranked(){
    return TREND.series.map(function(s){ return { s: s, v: s.values[TREND.basis], prev: s.values[TREND.basis - 1] }; })
      .sort(function(a, b){ return b.v - a.v; });
  }

  function renderRanks(){
    var r = ranked();
    document.getElementById('trendLegend').innerHTML = r.map(function(x){
      return '<span><i style="background:' + x.s.color + '"></i>' + esc(x.s.name) + '</span>';
    }).join('');
    document.getElementById('rankGrid').innerHTML = r.map(function(x, i){
      var d = x.v - x.prev;
      var pct = Math.abs(d / x.prev * 100).toFixed(1);
      var up = d >= 0;
      return '<div class="rank-row">' +
        '<span class="rank-no">' + String(i + 1).padStart(2, '0') + '</span>' +
        '<div class="rank-main">' +
          '<h3 class="rank-name">' + esc(x.s.name) + '</h3>' +
          '<div class="rank-bar"><i style="width:' + Math.min(100, x.v) + '%;background:' + x.s.color + '"></i></div>' +
        '</div>' +
        '<p class="rank-val"><span>11월 지수</span><b>' + x.v + '</b></p>' +
        '<p class="rank-delta ' + (up ? 'is-up' : 'is-down') + '">' + (up ? '▲' : '▼') + ' ' + Math.abs(d) +
        '<br><span>(' + (up ? '+' : '-') + pct + '%)</span></p>' +
      '</div>';
    }).join('');
  }

  function renderChart(range){
    var W = Math.max(260, chartEl.clientWidth || 600);
    var H = W < 560 ? 230 : 312;
    var pad = { l: 34, r: 14, t: 28, b: 30 };
    var n = range;
    var i0 = TREND.months.length - range;
    var xs = [];
    for (var k = 0; k < n; k++) xs.push(pad.l + (W - pad.l - pad.r) * (n === 1 ? 0.5 : k / (n - 1)));
    var yMin = 30, yMax = 110;
    function y(v){ return pad.t + (yMax - v) / (yMax - yMin) * (H - pad.t - pad.b); }

    var out = [];
    out.push('<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" height="' + H + '" role="img" aria-label="학부모 검색 트렌드 TOP 5 꺾은선 그래프 (샘플 시안 데이터)">');
    [40, 60, 80, 100].forEach(function(g){
      var yy = y(g);
      out.push('<line x1="' + pad.l + '" x2="' + (W - pad.r) + '" y1="' + yy + '" y2="' + yy + '" stroke="#EFEAE1" stroke-width="1"/>');
      out.push('<text x="' + (pad.l - 8) + '" y="' + (yy + 4) + '" text-anchor="end" font-size="11" fill="#A8A29E">' + g + '</text>');
    });
    if (TREND.basis >= i0){
      var bx = xs[TREND.basis - i0];
      out.push('<line x1="' + bx + '" x2="' + bx + '" y1="' + pad.t + '" y2="' + (H - pad.b) + '" stroke="#D6CFC3" stroke-width="1" stroke-dasharray="3 4"/>');
      out.push('<text x="' + bx + '" y="' + (pad.t - 10) + '" text-anchor="middle" font-size="11" font-weight="700" fill="#7C2D12">순위 기준 11월</text>');
    }
    var step = (W < 560 && n > 6) ? 2 : 1;
    for (var m = 0; m < n; m++){
      var mi = i0 + m;
      if (m % step !== 0 && m !== n - 1) continue;
      var label = TREND.months[mi] + (mi === TREND.cur ? '*' : '');
      out.push('<text x="' + xs[m] + '" y="' + (H - 8) + '" text-anchor="middle" font-size="11" fill="' + (mi === TREND.cur ? '#EA580C' : '#A8A29E') + '">' + label + '</text>');
    }
    ranked().slice().reverse().forEach(function(x){
      var s = x.s, pts = [];
      for (var p = 0; p < n; p++) pts.push(xs[p].toFixed(1) + ',' + y(s.values[i0 + p]).toFixed(1));
      out.push('<polyline fill="none" stroke="' + s.color + '" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" points="' + pts.join(' ') + '"/>');
      if (n <= 6){
        for (var q = 0; q < n; q++){
          out.push('<circle cx="' + xs[q].toFixed(1) + '" cy="' + y(s.values[i0 + q]).toFixed(1) + '" r="3" fill="#fff" stroke="' + s.color + '" stroke-width="2"/>');
        }
      } else {
        out.push('<circle cx="' + xs[n - 1].toFixed(1) + '" cy="' + y(s.values[i0 + n - 1]).toFixed(1) + '" r="3.5" fill="#fff" stroke="' + s.color + '" stroke-width="2.4"/>');
      }
    });
    out.push('</svg>');
    chartEl.innerHTML = out.join('');
  }

  document.querySelectorAll('.tab').forEach(function(btn){
    btn.addEventListener('click', function(){
      currentRange = parseInt(btn.getAttribute('data-range'), 10);
      document.querySelectorAll('.tab').forEach(function(b){
        var on = b === btn;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-selected', on ? 'true' : 'false');
      });
      renderChart(currentRange);
    });
  });

  var rzT;
  window.addEventListener('resize', function(){
    clearTimeout(rzT);
    rzT = setTimeout(function(){ renderChart(currentRange); }, 150);
  });

  /* ================= ④ 이번 달 교육·진학 한 권 (플립 매거진) ================= */
  var flip = document.getElementById('flip');
  var spread = document.getElementById('flipSpread');
  var flipIdx = 0;
  var fadeTimer = null;

  function paintFlip(){
    var a = FLIP[flipIdx];
    document.getElementById('flipImg').src = a.image;
    document.getElementById('flipImg').alt = a.alt || a.title;
    var tag = document.getElementById('flipTag');
    tag.textContent = a.tag;
    tag.className = 'flip-tag' + (a.main ? '' : ' is-sub');
    document.getElementById('flipCat').textContent = a.category;
    document.getElementById('flipDate').textContent = a.published;
    document.getElementById('flipTitle').textContent = a.title;
    document.getElementById('flipDek').textContent = a.dek;
    document.getElementById('flipPoints').innerHTML = a.bullets.map(function(b){ return '<li>' + esc(b) + '</li>'; }).join('');
    document.getElementById('flipSource').textContent = '출처 · ' + a.source;
    document.getElementById('flipQuote').textContent = a.quote;
    document.getElementById('flipLink').href = a.url;
    document.getElementById('flipPage').textContent = (flipIdx + 1) + ' / ' + FLIP.length;
    document.getElementById('flipDots').innerHTML = FLIP.map(function(_, k){
      return '<button type="button" data-k="' + k + '" class="' + (k === flipIdx ? 'is-on' : '') + '" aria-label="' + (k + 1) + '번째 기사"></button>';
    }).join('');
  }

  function renderFlip(i, animate){
    flipIdx = ((i % FLIP.length) + FLIP.length) % FLIP.length;
    if (!animate){ if (fadeTimer){ clearTimeout(fadeTimer); fadeTimer = null; } flip.classList.remove('is-fading'); paintFlip(); return; }
    if (fadeTimer) clearTimeout(fadeTimer);
    flip.classList.add('is-fading');
    fadeTimer = setTimeout(function(){
      paintFlip();
      flip.classList.remove('is-fading');
      fadeTimer = null;
    }, 120);
  }

  document.getElementById('flipPrev').addEventListener('click', function(){ renderFlip(flipIdx - 1, true); });
  document.getElementById('flipNext').addEventListener('click', function(){ renderFlip(flipIdx + 1, true); });
  document.getElementById('flipDots').addEventListener('click', function(e){
    var b = e.target.closest('button');
    if (!b) return;
    renderFlip(parseInt(b.getAttribute('data-k'), 10), true);
  });

  // 키보드 좌우키 (플립 뷰어가 화면에 보일 때만)
  var flipVisible = false;
  if ('IntersectionObserver' in window){
    new IntersectionObserver(function(entries){ flipVisible = entries[0].isIntersecting; }, { threshold: 0.2 }).observe(flip);
  } else {
    flipVisible = true;
  }
  document.addEventListener('keydown', function(e){
    if (!flipVisible) return;
    var t = e.target, tag = ((t && t.tagName) || '').toLowerCase();
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || (t && t.isContentEditable)) return;
    if (e.key === 'ArrowLeft'){ e.preventDefault(); renderFlip(flipIdx - 1, true); }
    else if (e.key === 'ArrowRight'){ e.preventDefault(); renderFlip(flipIdx + 1, true); }
  });

  // 모바일 스와이프
  var tsX = 0, tsY = 0, touching = false;
  spread.addEventListener('touchstart', function(e){
    var t = e.touches[0]; tsX = t.clientX; tsY = t.clientY; touching = true;
  }, { passive: true });
  spread.addEventListener('touchend', function(e){
    if (!touching) return;
    touching = false;
    var t = e.changedTouches[0];
    var dx = t.clientX - tsX, dy = t.clientY - tsY;
    if (Math.abs(dx) > 42 && Math.abs(dx) > Math.abs(dy) * 1.4){
      renderFlip(flipIdx + (dx < 0 ? 1 : -1), true);
    }
  }, { passive: true });

  /* ================= ⑤ 유튜브 (지금은 숨김 · 추후 링크 업데이트 때 복원) =================
     대표님 요청으로 v2 화면에서는 유튜브 메뉴·섹션을 모두 뺐습니다.
     다시 넣을 때는 위 <main> 안의 주석 자리에 섹션을 넣고 아래 주석을 풀면 됩니다.
  var VIDEOS = [];
  //   - 주소 형태: https://www.youtube.com/watch?v=영상ID / https://youtu.be/영상ID /
  //                https://www.youtube.com/shorts/영상ID / https://www.youtube.com/embed/영상ID
  //   - 제목을 직접 붙이려면: { url: 'https://youtu.be/영상ID', title: '영상 제목' }
  function ytId(v){
    var s = typeof v === 'string' ? v : (v && v.url) || '';
    var m = s.match(/(?:youtu\.be\/|v=|shorts\/|embed\/|live\/)([A-Za-z0-9_-]{11})/);
    return m ? m[1] : '';
  }
  */

  /* ================= ⑥ 아카이브 (검색 + 코너 필터) ================= */
  var CATS = __CATS_JSON__;
  var PAGE = 9;
  var arcState = { cat: '전체', q: '', shown: PAGE };
  var chipsEl = document.getElementById('arcChips');
  var gridEl = document.getElementById('arcGrid');
  var moreEl = document.getElementById('arcMore');
  var countEl = document.getElementById('arcCount');
  var searchEl = document.getElementById('arcSearch');

  chipsEl.innerHTML = CATS.map(function(c, i){
    return '<button type="button" class="chipbtn' + (i === 0 ? ' is-on' : '') + '" data-cat="' + esc(c) + '" role="tab" aria-selected="' + (i === 0) + '">' + esc(c) + '</button>';
  }).join('');

  function syncChips(){
    Array.prototype.forEach.call(chipsEl.children, function(c){
      var on = c.getAttribute('data-cat') === arcState.cat;
      c.classList.toggle('is-on', on);
      c.setAttribute('aria-selected', on ? 'true' : 'false');
    });
  }

  function filtered(){
    var q = arcState.q.trim().toLowerCase();
    return ARTICLES.filter(function(a){
      if (arcState.cat !== '전체' && a.category !== arcState.cat) return false;
      if (!q) return true;
      return (a.title + ' ' + a.dek + ' ' + a.category + ' ' + a.oneLine).toLowerCase().indexOf(q) !== -1;
    });
  }

  function renderArchive(){
    var list = filtered();
    var slice = list.slice(0, arcState.shown);

    if (slice.length){
      gridEl.innerHTML = slice.map(function(a){
        return '<a class="acard" href="' + a.url + '" target="_blank" rel="noopener">' +
          '<div class="acard-img"><img src="' + a.image + '" alt="' + esc(a.alt || a.title) + '" loading="lazy"></div>' +
          '<div class="acard-body">' +
            '<p class="acard-meta"><span class="cat">' + esc(a.category) + '</span><span>' + a.published + '</span></p>' +
            '<h3 class="acard-title">' + esc(a.title) + '</h3>' +
            '<p class="acard-dek">' + esc(a.dek) + '</p>' +
          '</div>' +
        '</a>';
      }).join('');
    } else {
      gridEl.innerHTML = '<p class="arc-empty">찾는 기사가 없습니다. 다른 검색어나 코너로 찾아보세요.</p>';
    }

    var filtering = arcState.cat !== '전체' || arcState.q.trim() !== '';
    countEl.textContent = (filtering ? '검색 결과 ' : '전체 ') + list.length + '건' +
      (list.length > slice.length ? ' · ' + slice.length + '건 표시 중' : '');

    var left = list.length - slice.length;
    moreEl.style.display = left > 0 ? '' : 'none';
    if (left > 0) moreEl.textContent = '기사 더 보기 (+' + Math.min(PAGE, left) + '건)';
  }

  chipsEl.addEventListener('click', function(e){
    var b = e.target.closest('.chipbtn');
    if (!b) return;
    arcState.cat = b.getAttribute('data-cat');
    arcState.shown = PAGE;
    syncChips();
    renderArchive();
  });
  searchEl.addEventListener('input', function(){
    arcState.q = searchEl.value;
    arcState.shown = PAGE;
    renderArchive();
  });
  moreEl.addEventListener('click', function(){
    arcState.shown += PAGE;
    renderArchive();
  });
  document.querySelectorAll('[data-jump-cat]').forEach(function(el){
    el.addEventListener('click', function(){
      var cat = el.getAttribute('data-jump-cat');
      if (CATS.indexOf(cat) === -1) return;
      arcState.cat = cat;
      arcState.q = '';
      arcState.shown = PAGE;
      searchEl.value = '';
      syncChips();
      renderArchive();
    });
  });

  /* ===== 기사 페이지 '신문에서 보기' 호환: index.html#article=<slug> → 해당 기사 전문으로 이동 ===== */
  (function(){
    var hm = /(?:^|[#&])article=([^&]+)/.exec(location.hash || '');
    if (!hm) return;
    var hs = '';
    try { hs = decodeURIComponent(hm[1]); } catch(e){ hs = hm[1]; }
    var hit = ARTICLES.filter(function(a){ return a.slug === hs; })[0];
    if (hit) location.replace(hit.url);
  })();

  /* ================= init ================= */
  paintQuote();
  renderRanks();
  renderChart(currentRange);
  renderFlip(0, false);
  renderArchive();
})();
</script>
</body>
</html>
'''


# ---------------------------------------------------------------- 1) index.html — v2 신문 1면풍 첫 화면
#   (원본 시안: handoffs/🔤-신문-v2-페이퍼로지-폰트-적용/build_v2.py · documents/previews/2026-12-26_jinhak_newspaper_v2.html)
#   · 1면: 최신 발행일 기준 자동 배치 — 톱기사 1 + 서브 2 + 단신 3 + 이달의 도서 + 오늘의 한 줄
#   · 오늘의 밑줄(검증된 실제 인용 3개) · 학부모 검색 트렌드(샘플 데이터) · 이번 달 한 권(최신 6건 플립)
#   · 최신 기사 아카이브(전체) · 특강·연수 문의
#   · 유튜브 메뉴·섹션은 넣지 않음(추후 복원용 주석만 유지)
ordered = sorted(arts, key=lambda a: str(a.get("published") or ""), reverse=True)
if not ordered:
    raise SystemExit("articles.json에 기사가 없습니다.")

lead = ordered[0]
subs = ordered[1:3]
briefs = ordered[3:6]
flip_src = ordered[:6]
book_rows = [a for a in ordered if a.get("category") == "이달의 도서"]
book = book_rows[0] if book_rows else None

feat_url = image_url(lead)
feat_alt = lead.get("imageAlt") or lead.get("title", "")

CONTACT_EMAIL = "dkcyber4@naver.com"

# --- 최신 기사 발행일로 날짜 표기를 자동 계산 (2026-12-26 → 토요일)
WEEKDAY_KO = ["월", "화", "수", "목", "금", "토", "일"]
try:
    _d = datetime.strptime(str(lead.get("published") or "")[:10], "%Y-%m-%d").date()
except ValueError:
    _d = datetime.now(KST).date()
_iso_latest = _d.strftime("%Y-%m-%d")
_wk = WEEKDAY_KO[_d.weekday()] + "요일"
TODAY_KO = "%d년 %d월 %d일 %s" % (_d.year, _d.month, _d.day, _wk)
TODAY_LONG = "%d. %02d. %02d. %s" % (_d.year, _d.month, _d.day, _wk)
today_arts = [a for a in ordered if str(a.get("published") or "")[:10] == _iso_latest]
n_today = len(today_arts)
n_overseas = sum(1 for a in today_arts if a.get("category") == "해외 AI·교육")
n_domestic = n_today - n_overseas


def rel_img(a):
    """articles.json의 image('./images/x.jpg') → index.html 기준 상대경로('images/x.jpg')."""
    img = str((a or {}).get("image") or "")
    if img.startswith("./"):
        img = img[2:]
    return img.lstrip("/")


def a_href(a):
    """기사 페이지 상대경로 — index.html과 같은 폴더 기준 a/<slug>.html."""
    return "a/" + str(a.get("slug") or "") + ".html"


def cat_span(c):
    return '<span class="cat">' + esc(c) + "</span>"


def short_dek(a, n=90):
    d = re.sub(r"\s+", " ", strip_html(a.get("dek") or "")).strip()
    return d if len(d) <= n else d[:n].rstrip() + "…"


def lead_card_html(a):
    title = a.get("title", "")
    href = esc(a_href(a))
    return (
        '\n<article class="lead">\n'
        '  <a class="lead-media" href="' + href + '" target="_blank" rel="noopener" aria-label="' + esc(title) + '">\n'
        '    <img src="' + esc(rel_img(a)) + '" alt="' + esc(a.get("imageAlt") or title) + '" fetchpriority="high">\n'
        '  </a>\n'
        '  <p class="lead-kicker">' + cat_span(a.get("category", "")) + '<span class="lead-flag">오늘의 톱기사</span><span class="lead-date">' + dot_date(a.get("published")) + '</span></p>\n'
        '  <h3 class="lead-title"><a href="' + href + '" target="_blank" rel="noopener">' + esc(title) + '</a></h3>\n'
        '  <p class="lead-dek">' + esc(a.get("dek", "")) + '</p>\n'
        '  <p class="lead-byline">출처 · ' + esc(a.get("source", "")) + '　<span class="lead-more"><a href="' + href + '" target="_blank" rel="noopener">기사 전문 읽기 →</a></span></p>\n'
        '</article>'
    )


def side_story_html(a):
    href = esc(a_href(a))
    return (
        '\n  <article class="sub">\n'
        '    <a class="sub-thumb" href="' + href + '" target="_blank" rel="noopener" tabindex="-1" aria-hidden="true"><img src="' + esc(rel_img(a)) + '" alt="" loading="eager"></a>\n'
        '    <div class="sub-body">\n'
        '      <p class="sub-meta">' + cat_span(a.get("category", "")) + '<span>' + dot_date(a.get("published")) + '</span></p>\n'
        '      <h3 class="sub-title"><a href="' + href + '" target="_blank" rel="noopener">' + esc(a.get("title", "")) + '</a></h3>\n'
        '      <p class="sub-dek">' + esc(short_dek(a, 78)) + '</p>\n'
        '    </div>\n'
        '  </article>'
    )


def front_side_html():
    parts = [side_story_html(a) for a in subs]
    duo = []
    if book is not None:
        bm = re.search(r"이달의 도서\s*(《[^》]+》)\s*…?\s*(.*)", book.get("title", ""))
        book_title = bm.group(1) if bm else book.get("title", "")
        book_sub = bm.group(2) if bm else ""
        duo.append(
            '    <div class="duo-row">\n'
            '      <p class="duo-label">이달의 도서</p>\n'
            '      <a class="duo-book" href="' + esc(a_href(book)) + '" target="_blank" rel="noopener">' + esc(book_title) + '</a>\n'
            '      <span class="duo-sub">' + esc(book_sub) + '</span>\n'
            '    </div>'
        )
    if lead.get("oneLine"):
        duo.append(
            '    <div class="duo-row">\n'
            '      <p class="duo-label">오늘의 한 줄</p>\n'
            '      <p class="duo-quote">“' + esc(lead.get("oneLine")) + '”</p>\n'
            '    </div>'
        )
    if briefs:
        lis = "".join(
            '<li><a href="' + esc(a_href(b)) + '" target="_blank" rel="noopener">' + cat_span(b.get("category", "")) + '<span>' + esc(b.get("title", "")) + '</span></a></li>'
            for b in briefs
        )
        duo.append(
            '    <div class="duo-row duo-briefs">\n'
            '      <p class="duo-label">오늘의 단신</p>\n'
            '      <ul class="brief-list">\n'
            '        ' + lis + '\n'
            '      </ul>\n'
            '    </div>'
        )
    return (
        '\n<aside class="front-side" aria-label="1면 서브 기사">'
        + '\n  <hr class="hair">\n'.join(parts)
        + '\n  <div class="side-duo">\n' + '\n'.join(duo) + '\n  </div>\n</aside>'
    )


front_html = (
    '\n<section class="wrap front" id="front">\n'
    '  <div class="front-bar">\n'
    '    <div class="front-bar-l"><span class="sec-kicker">1면</span><h2 class="sec-title">오늘의 뉴스</h2></div>\n'
    '    <p class="front-note">' + TODAY_LONG + ' · 오늘 새로 올라온 기사 ' + str(n_today) + '건</p>\n'
    '  </div>\n'
    '  <div class="front-grid">'
    + lead_card_html(lead) + front_side_html()
    + '\n  </div>\n</section>'
)

# --- 오늘의 밑줄 (검증된 실제 인용 3개 — 고정)
QUOTES = [
    {
        "id": "q1",
        "tab": "엄마에게 건네는 말",
        "quote": "재미있게 살겠다는 것은 어떻게 죽을 것인가에 대한 나의 답이다.",
        "by": "이서원, 《오십, 나는 재미있게 살기로 했다》 (나무사이, 2024) 첫머리",
        "note": "아이의 1막을 응원하느라 미뤄 둔 내 2막입니다. 오늘 달력에 내 이름 한 줄부터 적어 보세요.",
    },
    {
        "id": "q2",
        "tab": "아이와 읽는 문장",
        "quote": "내가 틀릴 수도 있습니다.",
        "by": "이서원, 《오십, 나는 재미있게 살기로 했다》 2장 소제목",
        "note": "정답을 말해 주려는 순간 대화가 끝납니다. 오늘 저녁, 아이에게 “엄마도 틀릴 수 있어”를 먼저 건네 보세요.",
    },
    {
        "id": "q3",
        "tab": "내일의 용기",
        "quote": "이제 시작이고 경험이다.",
        "by": "오현주 소장, %d년 %d월 %d일 아침 한 줄" % (_d.year, _d.month, _d.day),
        "note": "수능을 마쳤든 겨울방학을 앞뒀든, 아이에게 건네는 한 줄입니다. 결과가 아니라 오늘까지 해 본 것이 남습니다.",
    },
]

# --- 이번 달 교육·진학 한 권: 최신 6건 자동 플립 뷰어
#     v1 시안에서 손으로 다듬어 승인된 6건의 핵심 요약(승인 시안 그대로). 여기에 없는 새 기사는 본문 구조에서 자동 추출.
FLIP_BULLETS = {
    'cambridge-ai-principles-2026': ['성과 기준 — 제출물 품질이 아니라, AI를 치운 뒤 학생 혼자 할 수 있는 실력', '배제 대상 — 학생이 스스로 고민할 노력을 대신해 버리는 과도한 프롬프트 보조', '활용 방향 — 점진적으로 AI 도움을 줄여 독립 역량으로 연결, 핵심 결정은 교사·인간 책임'],
    'grade5-graduates-2028': ['수도권 20개 대학 교과전형 — 졸업 예정자만 선발: 2027학년도 3곳 → 2028학년도 13곳', '지역 대학 환산 A대학(80점 만점) — 상위 4~10%·23~34% 구간 졸업생이 재학생보다 5점 낮음', '지역 대학 환산 B대학(100점 만점) — 같은 구간에서 졸업생이 재학생보다 0.5점 불리하게 산출'],
    'gwangjin-school-guide-2027': ['일시·장소 — 2027년 1월 10일(일) 오후 2시 · 광진구청 대강당', '대상·인원 — 관내 예비 초등·초등 저학년 학생과 학부모 70가족(약 140명)', '강사 — 김지훤 교사(22년 경력 · 『똑똑한 학교생활 도감』 저자)'],
    'young-carer-support-2027': ['가족 중 아픈 분이 있어 아이가 자기 공부와 쉼을 뒤로 미루는 경우가 생각보다 많습니다.', '12월 24일 경기도교육청 보도자료에 따르면, 학교가 이제 그런 가족돌봄청소년을 먼저 발견하고 지역 돌봄과 연결하는 안전망을 넓힙니다.'],
    'tonghap-suneung-2028': ['국어 — 화법과 언어·독서와 작문·문학을 통합해 출제 — 선택과목 폐지', '수학 — 대수·미적분Ⅰ·확률과 통계 공통 — 미적분Ⅱ·기하 수능 범위에서 제외', '탐구 — 사회·과학 2과목 선택 → 문·이과 구분 없이 통합사회·통합과학 모두 응시'],
    'seoul-literacy-ordinance-2026': ['교육감의 책무 — 문해력 교육 진흥을 위한 책임을 규정', '3년마다 기본계획 — 학생 문해력 교육 지원 기본계획 수립·시행', '교육사업 — 읽기·쓰기 및 정보 이해·판단·표현 능력 향상을 위한 사업'],
}


def auto_bullets(a, n=3):
    """새 기사용 핵심 요약 자동 추출: 표(항목 — 내용) → 목록 → 첫 문단 문장 순."""
    blocks = a.get("blocks") or []
    out = []

    def clean(s):
        s = re.sub(r"<br\s*/?>", " ", str(s or ""), flags=re.I)
        s = re.sub(r"<[^>]+>", "", s)
        return re.sub(r"\s+", " ", s).strip()

    for b in blocks:
        if b.get("t") != "table":
            continue
        for r in b.get("rows") or []:
            cells = [clean(c) for c in r]
            if len(cells) >= 2 and re.search(r"[가-힣]", cells[1]) and len(cells[1]) >= 8:
                out.append((cells[0] + " — " + cells[1]) if cells[0] else cells[1])
                if len(out) >= n:
                    return out[:n]
        if out:
            return out[:n]
    for b in blocks:
        if b.get("t") in ("list", "ul", "ol"):
            for it in b.get("items") or []:
                t = clean(it)
                if t:
                    out.append(t)
                if len(out) >= n:
                    return out[:n]
        if out:
            return out[:n]
    for b in blocks:
        if b.get("t") in (None, "p") and b.get("x"):
            for s in re.split(r"(?<=[.!?])\s+", clean(b["x"])):
                if len(s) >= 10:
                    out.append(s)
                if len(out) >= n:
                    return out[:n]
    return out[:n]


def flip_entry(a, main):
    return {
        "tag": "오늘의 3선" if main else "이달의 읽을거리",
        "main": main,
        "category": a.get("category", ""),
        "published": dot_date(a.get("published")),
        "title": a.get("title", ""),
        "dek": a.get("dek", ""),
        "bullets": FLIP_BULLETS.get(a.get("slug")) or auto_bullets(a, 3),
        "source": a.get("source", ""),
        "quote": a.get("oneLine", ""),
        "image": rel_img(a),
        "alt": a.get("imageAlt") or a.get("title", ""),
        "url": a_href(a),
    }


FLIP = [flip_entry(a, i < 3) for i, a in enumerate(flip_src)]
ARTICLES = [
    {
        "slug": a.get("slug", ""),
        "category": a.get("category", ""),
        "title": a.get("title", ""),
        "dek": a.get("dek", ""),
        "oneLine": a.get("oneLine", ""),
        "image": rel_img(a),
        "alt": a.get("imageAlt") or a.get("title", ""),
        "published": dot_date(a.get("published")),
        "date": a.get("published", ""),
        "url": a_href(a),
    }
    for a in ordered
]

CAT_ORDER = ["초등", "중등", "고등", "대학생", "부모도 공부한다", "따뜻한 일상", "해외 AI·교육", "이달의 도서"]
_present = [c for c in CAT_ORDER if any(a.get("category") == c for a in arts)]
_extra = sorted({str(a.get("category")) for a in arts if a.get("category") and a.get("category") not in CAT_ORDER})
CATS = ["전체"] + _present + _extra


def js_json(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")


# --- 상단 티커·제호·홈 메타 (값은 articles.json 기준 자동 계산)
TICKER = (
    '<span class="live"><i></i>LIVE</span>\n'
    '        <span>국내 <b>' + str(n_domestic) + '건</b></span><em class="sep">|</em>\n'
    '        <span>해외 AI·교육 <b>' + str(n_overseas) + '건</b></span><em class="sep">|</em>\n'
    '        <span>누적 <b>' + str(len(arts)) + '건</b></span><em class="sep tk-opt">|</em>\n'
    '        <span class="tk-opt">매일 오전 6시 업데이트</span>'
)
MAST_DATE = TODAY_KO + '<span class="dot">·</span><span class="issue">제' + str(len(arts)) + '호</span>'
ARCH_LEAD = str(len(ordered)) + "건의 기사를 검색하거나 코너별로 골라 보세요. 기사를 누르면 전문으로 이동합니다."

PAGE_TITLE = "더콘텐츠스쿨 교육·진학뉴스 | 초등부터 대학생, 부모의 공부까지 — 매일 아침 교육 신문"
PAGE_DESC = "오현주 강사(더콘텐츠스쿨 진학연구소)가 초등부터 대학생, 부모의 공부와 따뜻한 일상까지 교육 뉴스를 출처와 함께 정리해 전하는 웹매거진. 초등·중등·고등·대학생·부모도 공부한다·따뜻한 일상·이달의 도서 7개 코너로 매일 아침 6시에 업데이트합니다."
OG_DESC = "입시 뉴스는 쏟아지는데, 읽을 시간은 없습니다. 초등부터 대학생까지, 부모의 공부와 따뜻한 일상까지 — 오현주 강사가 오늘 쓸 수 있는 교육 뉴스만 골라 출처와 함께 정리했습니다."
TW_DESC = "초등부터 대학생, 부모의 공부와 따뜻한 일상까지 — 오현주 강사가 전하는 매일 아침 교육 신문"

HEAD_META = "\n".join([
    "<title>" + esc(PAGE_TITLE) + "</title>",
    '<meta name="description" content="' + esc(PAGE_DESC) + '">',
    '<meta name="author" content="더콘텐츠스쿨 진학연구소 오현주">',
    '<meta name="robots" content="index, follow, max-image-preview:large">',
    '<link rel="canonical" href="' + esc(BASE) + '">',
    '<link rel="alternate" type="application/rss+xml" title="더콘텐츠스쿨 교육·진학뉴스" href="rss.xml">',
    '<link rel="sitemap" type="application/xml" title="Sitemap" href="sitemap.xml">',
    '<meta property="og:type" content="website">',
    '<meta property="og:site_name" content="' + esc(SITE_NAME) + '">',
    '<meta property="og:locale" content="ko_KR">',
    '<meta property="og:title" content="' + esc(PAGE_TITLE) + '">',
    '<meta property="og:description" content="' + esc(OG_DESC) + '">',
    '<meta property="og:url" content="' + esc(BASE) + '">',
    '<meta property="og:image" content="' + esc(feat_url or "") + '">',
    '<meta property="og:image:width" content="1200">',
    '<meta property="og:image:height" content="675">',
    '<meta property="og:image:alt" content="' + esc(feat_alt) + '">',
    '<meta name="twitter:card" content="summary_large_image">',
    '<meta name="twitter:title" content="' + esc(SITE_NAME) + '">',
    '<meta name="twitter:description" content="' + esc(TW_DESC) + '">',
    '<meta name="twitter:image" content="' + esc(feat_url or "") + '">',
    '<meta name="theme-color" content="#1E3A8A">',
    '<link rel="icon" href="data:image/svg+xml,<svg xmlns=\'http://www.w3.org/2000/svg\' viewBox=\'0 0 100 100\'><rect width=\'100\' height=\'100\' rx=\'20\' fill=\'%231E3A8A\'/><text x=\'50\' y=\'70\' font-size=\'52\' text-anchor=\'middle\' fill=\'%23fff\' font-family=\'serif\'>津</text></svg>">',
    '<link rel="preconnect" href="https://fonts.googleapis.com">',
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
    '<link rel="preconnect" href="https://fastly.jsdelivr.net" crossorigin>',
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+KR:wght@700&display=swap">',
    '<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">',
])

index_html = (INDEX_TEMPLATE
              .replace("__HEAD_META__", HEAD_META)
              .replace("__TICKER__", TICKER)
              .replace("__MAST_DATE__", MAST_DATE)
              .replace("__FRONT_HTML__", front_html)
              .replace("__ARCH_LEAD__", ARCH_LEAD)
              .replace("__FORM_URL__", esc(FORM_URL))
              .replace("__MAILTO_URL__", esc(MAILTO_URL))
              .replace("__CONTACT_EMAIL__", CONTACT_EMAIL)
              .replace("__CATS_JSON__", js_json(CATS))
              .replace("__FLIP_JSON__", js_json(FLIP))
              .replace("__ARTICLES_JSON__", js_json(ARTICLES))
              .replace("__QUOTES_JSON__", js_json(QUOTES)))
_left = re.findall(r"__[A-Z_]+__", index_html)
if _left:
    raise SystemExit("index.html: 채우지 못한 자리표시자 %s" % _left)
(HERE / "index.html").write_text(index_html, encoding="utf-8")
print("index.html(v2 신문 1면풍) 생성:", len(index_html), "자 · 기사", len(arts), "건 · 1면 톱기사:", lead.get("slug"))
print("대표 이미지:", feat_url or "(없음)")


# --- 기사별 정적 페이지: article.css(기존 지면 CSS 원문)를 그대로 써서 기사 페이지 디자인을 유지한다.
CSS = (HERE / "article.css").read_text(encoding="utf-8")
DEFAULT_OG = feat_url or (BASE + "images/susi-final-2027.jpg")
TEMPLATE = (HERE / "article_template.html").read_text(encoding="utf-8")


def jsonld(a, url, img):
    ld = {
        "@context": "https://schema.org",
        "@type": "NewsArticle",
        "headline": a.get("title", ""),
        "description": a.get("dek", ""),
        "datePublished": a.get("published", ""),
        "dateModified": a.get("published", ""),
        "articleSection": a.get("category", ""),
        "inLanguage": "ko",
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "author": {"@type": "Person", "name": "오현주", "jobTitle": "더콘텐츠스쿨 진학연구소 소장"},
        "publisher": {"@type": "Organization", "name": "더콘텐츠스쿨 진학연구소"},
    }
    if img:
        ld["image"] = [img]
    return json.dumps(ld, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def render_article(a):
    slug = a["slug"]
    if "/" in slug or "\\" in slug or ".." in slug or not re.fullmatch(r"[A-Za-z0-9._-]+", slug):
        raise SystemExit(f"슬러그에 파일 이름으로 쓸 수 없는 글자가 있습니다: {slug!r}")
    url = article_url(slug)
    img = image_url(a) or DEFAULT_OG
    title = a.get("title", "")
    rep = {
        "FULL_TITLE": esc(title + " | " + SITE_NAME),
        "TITLE": esc(title),
        "DESC": esc(a.get("dek", "")),
        "URL": esc(url),
        "IMAGE": esc(img),
        "IMAGE_ALT": esc(a.get("imageAlt") or title),
        "PUBLISHED": esc(a.get("published", "")),
        "CATEGORY": esc(a.get("category", "")),
        "SLUG": esc(slug),
        "SLUG_URL": esc(urllib.parse.quote(slug, safe="")),
        "SITE_NAME": esc(SITE_NAME),
        "CSS": CSS,
        "JSONLD": jsonld(a, url, img),
        "STORY": story_html(a, slug),
        "FORM_URL": esc(FORM_URL),
        "MAILTO_URL": esc(MAILTO_URL),
    }
    page = TEMPLATE
    for k, v in rep.items():
        page = page.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", page)
    if left:
        raise SystemExit(f"{slug}: 채우지 못한 자리표시자 {left}")
    return page


adir = HERE / "a"
adir.mkdir(exist_ok=True)
valid = {a["slug"] for a in arts}
for old in adir.glob("*.html"):
    if old.stem not in valid:
        old.unlink()
        print("지운 정적 기사(articles.json에 없음):", old.name)
for a in arts:
    (adir / f"{a['slug']}.html").write_text(render_article(a), encoding="utf-8")
print("a/<slug>.html 생성:", len(arts), "건")

# 2) rss.xml
now = datetime.now(KST).strftime("%a, %d %b %Y %H:%M:%S +0900")

items = []
for a in arts:
    enclosure = ""
    if image_url(a):
        enclosure = (
            f'\n    <enclosure url="{esc(image_url(a))}" type="image/jpeg" '
            f'length="{image_bytes(a)}"/>'
        )
    items.append(
        "  <item>\n"
        f"    <title>{esc(a['title'])}</title>\n"
        f"    <link>{esc(article_url(a['slug']))}</link>\n"
        f"    <guid isPermaLink=\"true\">{esc(article_url(a['slug']))}</guid>\n"
        f"    <category>{esc(a['category'])}</category>\n"
        f"    <description>{esc(a['dek'])}</description>{enclosure}\n"
        "  </item>"
    )

channel_image = ""
if feat_url:
    channel_image = (
        "\n  <image>\n"
        f"    <url>{esc(feat_url)}</url>\n"
        f"    <title>{esc(site.get('name', '더콘텐츠스쿨 진학뉴스'))}</title>\n"
        f"    <link>{BASE}</link>\n"
        "  </image>"
    )

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>{esc(site.get('name','더콘텐츠스쿨 교육·진학뉴스'))}</title>
  <link>{BASE}</link>
  <description>{esc(site.get('tagline',''))} — 더콘텐츠스쿨 진학연구소 오현주 소장</description>
  <language>ko</language>
  <lastBuildDate>{now}</lastBuildDate>{channel_image}
{chr(10).join(items)}
</channel>
</rss>
"""
(HERE / "rss.xml").write_text(rss, encoding="utf-8")
print("rss.xml 갱신:", len(arts), "건")

# 3) sitemap.xml — 구글 서치 콘솔·네이버 서치어드바이저 제출용
#    홈 + 기사 1건당 한 줄(a/<slug>.html). 기사를 추가하고 build.py를 돌리면 자동으로 늘어납니다.
site_updated = site.get("updated") or max((a.get("published", "") for a in arts), default="") or datetime.now(KST).date().isoformat()
urls = [
    "  <url>\n"
    f"    <loc>{esc(BASE)}</loc>\n"
    f"    <lastmod>{esc(site_updated)}</lastmod>\n"
    "    <changefreq>daily</changefreq>\n"
    "    <priority>1.0</priority>\n"
    "  </url>"
]
for a in arts:
    urls.append(
        "  <url>\n"
        f"    <loc>{esc(article_url(a['slug']))}</loc>\n"
        f"    <lastmod>{esc(a.get('published', site_updated))}</lastmod>\n"
        "    <changefreq>monthly</changefreq>\n"
        "    <priority>0.7</priority>\n"
        "  </url>"
    )
sitemap = (
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(urls)
    + "\n</urlset>\n"
)
(HERE / "sitemap.xml").write_text(sitemap, encoding="utf-8")
print("sitemap.xml 갱신:", len(arts) + 1, "개 주소 (홈 + 기사", len(arts), "건)")

# 4) robots.txt — 아래 주소는 사이트 폴더 기준입니다.
#    검색 로봇이 읽는 robots.txt는 도메인 최상위(https://moonflowergarden123-arch.github.io/robots.txt)여야 하므로,
#    서치 콘솔·서치어드바이저에서는 sitemap.xml 주소를 직접 제출해 주세요.
robots = (
    "User-agent: *\n"
    "Allow: /\n"
    "\n"
    f"Sitemap: {BASE}sitemap.xml\n"
)
(HERE / "robots.txt").write_text(robots, encoding="utf-8")
print("robots.txt 갱신")
