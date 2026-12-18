#!/usr/bin/env python3
"""articles.json → index.html 내장 예비본·대표 이미지 메타 + rss.xml + sitemap.xml + robots.txt 재생성.

사용법:  python3 build.py
기사를 articles.json에 추가한 뒤 이 스크립트를 돌리고 커밋하면 됩니다.

- index.html 안의 <script id="fallback-data"> 예비본을 articles.json으로 갱신
- og:image / og:image:alt / twitter:image 를 톱기사(featured)의 image로 갱신
- rss.xml의 기사별 <enclosure>와 채널 <image>를 같은 이미지로 갱신
- sitemap.xml(홈 + 기사별 주소)·robots.txt를 articles.json 기준으로 갱신
"""
import json, re, html, pathlib
from datetime import datetime, timedelta, timezone

HERE = pathlib.Path(__file__).resolve().parent
BASE = "https://moonflowergarden123-arch.github.io/lecture-board/jinhak-news/"
KST = timezone(timedelta(hours=9))

data = json.loads((HERE / "articles.json").read_text(encoding="utf-8"))
site = data.get("site", {})
arts = data.get("articles", [])


def esc(x):
    return html.escape(str(x), quote=True)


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
        f"    <link>{BASE}#article={a['slug']}</link>\n"
        f"    <guid isPermaLink=\"true\">{BASE}#article={a['slug']}</guid>\n"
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
#    홈 + 기사 1건당 한 줄. 기사를 추가하고 build.py를 돌리면 자동으로 늘어납니다.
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
        f"    <loc>{esc(BASE)}#article={esc(a['slug'])}</loc>\n"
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
