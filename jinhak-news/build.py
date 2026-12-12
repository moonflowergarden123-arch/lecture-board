#!/usr/bin/env python3
"""articles.json → index.html 내장 예비본 + rss.xml 재생성.

사용법:  python3 build.py
기사를 articles.json에 추가한 뒤 이 스크립트를 돌리고 커밋하면 됩니다.
"""
import json, re, html, pathlib

HERE = pathlib.Path(__file__).resolve().parent
BASE = "https://moonflowergarden123-arch.github.io/lecture-board/jinhak-news/"

data = json.loads((HERE / "articles.json").read_text(encoding="utf-8"))
site = data.get("site", {})
arts = data.get("articles", [])

# 1) index.html 내장 예비본
compact = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
p = HERE / "index.html"
s = p.read_text(encoding="utf-8")
pattern = re.compile(r'(<script type="application/json" id="fallback-data">)(.*?)(</script>)', re.S)
if not pattern.search(s):
    raise SystemExit("fallback-data 블록을 찾지 못했습니다.")
s = pattern.sub(lambda m: m.group(1) + compact + m.group(3), s, count=1)
p.write_text(s, encoding="utf-8")
print("index.html 예비본 갱신:", len(compact), "자")

# 2) rss.xml
def esc(x):
    return html.escape(str(x), quote=True)

items = []
for a in arts:
    items.append(
        "  <item>\n"
        f"    <title>{esc(a['title'])}</title>\n"
        f"    <link>{BASE}#article={a['slug']}</link>\n"
        f"    <guid isPermaLink=\"true\">{BASE}#article={a['slug']}</guid>\n"
        f"    <category>{esc(a['category'])}</category>\n"
        f"    <description>{esc(a['dek'])}</description>\n"
        "  </item>"
    )

rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>{esc(site.get('name','더콘텐츠스쿨 진학뉴스'))}</title>
  <link>{BASE}</link>
  <description>{esc(site.get('tagline',''))} — 더콘텐츠스쿨 진학연구소 오현주 소장</description>
  <language>ko</language>
  <lastBuildDate>Sat, 12 Dec 2026 09:00:00 +0900</lastBuildDate>
{chr(10).join(items)}
</channel>
</rss>
"""
(HERE / "rss.xml").write_text(rss, encoding="utf-8")
print("rss.xml 갱신:", len(arts), "건")
