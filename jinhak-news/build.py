#!/usr/bin/env python3
"""articles.json → index.html 내장 예비본·대표 이미지 메타 + 기사별 정적 페이지(a/<slug>.html) + rss.xml + sitemap.xml + robots.txt 재생성.

사용법:  python3 build.py
기사를 articles.json에 추가한 뒤 이 스크립트를 돌리고 커밋하면 됩니다.

- a/<slug>.html : 기사마다 하나씩 만드는 검색·미리보기(OG)용 정적 페이지.
                  전체 본문을 HTML에 그대로 심고, index.html과 같은 디자인·인쇄·글자 크기·공유 기능을 담는다.
                  <title>·description·og:title·og:description·og:image·og:url 이 그 기사 것으로 들어간다.
- index.html 안의 <script id="fallback-data"> 예비본을 articles.json으로 갱신
- og:image / og:image:alt / twitter:image 를 톱기사(featured)의 image로 갱신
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


featured = next((a for a in arts if a.get("featured")), arts[0] if arts else None)
feat_url = image_url(featured)
feat_alt = (featured or {}).get("imageAlt") or (featured or {}).get("title", "")

# 1) index.html — 예비본 + 대표 이미지 메타
p = HERE / "index.html"
s = p.read_text(encoding="utf-8")
compact = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
pattern = re.compile(r'(<script type="application/json" id="fallback-data">)(.*?)(</script>)', re.S)
if not pattern.search(s):
    raise SystemExit("fallback-data 블록을 찾지 못했습니다.")
s = pattern.sub(lambda m: m.group(1) + compact + m.group(3), s, count=1)


def set_meta(text, key, value):
    """name=/property= 메타 태그의 content를 교체하고, 없으면 추가하지 않고 알린다."""
    pat = re.compile(r'(<meta (?:property|name)="' + re.escape(key) + r'" content=")[^"]*(")')
    if not pat.search(text):
        raise SystemExit(f"{key} 메타 태그를 찾지 못했습니다. index.html을 확인하세요.")
    return pat.sub(lambda m: m.group(1) + esc(value) + m.group(2), text, count=1)


if feat_url:
    s = set_meta(s, "og:image", feat_url)
    s = set_meta(s, "og:image:alt", feat_alt)
    s = set_meta(s, "twitter:image", feat_url)

p.write_text(s, encoding="utf-8")
print("index.html 예비본 갱신:", len(compact), "자")
print("대표 이미지:", feat_url or "(없음)")

# --- 기사별 정적 페이지: index.html의 <style>을 그대로 써서 디자인을 맞춘다.
m_css = re.search(r"<style>(.*?)</style>", s, re.S)
if not m_css:
    raise SystemExit("index.html의 <style> 블록을 찾지 못했습니다.")
CSS = m_css.group(1)
m_og = re.search(r'<meta property="og:image" content="([^"]*)"', s)
DEFAULT_OG = html.unescape(m_og.group(1)) if m_og else (BASE + "images/susi-final-2027.jpg")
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
