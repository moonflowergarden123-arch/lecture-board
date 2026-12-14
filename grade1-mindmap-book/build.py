# -*- coding: utf-8 -*-
"""초1 국어·수학·바즐슬 /mindmap 스타일별 프롬프트북 — index.html 생성기"""
import html
import re
from pathlib import Path

OUT = Path(__file__).parent / "index.html"

# ─────────────────────────── 공통 SVG 조각 ───────────────────────────
INK = "#0F172A"


def T(x, y, s, size=16, fill=INK, weight=700, anchor="middle", rot=None, ls=None, op=None):
    a = (f'x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
         f'text-anchor="{anchor}" font-family="Paperlogy, sans-serif"')
    if rot is not None:
        a += f' transform="rotate({rot} {x} {y})"'
    if ls is not None:
        a += f' letter-spacing="{ls}"'
    if op is not None:
        a += f' opacity="{op}"'
    return f'<text {a}>{html.escape(s)}</text>'


# ── 01 손글씨 ─────────────────────────────────────────────
def pv_handwritten(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="손글씨 스타일 마인드맵 미리보기">
  <defs><filter id="hw-t-{uid}" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="2"/><feDisplacementMap in="SourceGraphic" scale="0.6"/></filter></defs>
  <rect width="400" height="440" fill="#FFFCF0"/>
  <g stroke="#EFE3C6" stroke-width="1">
    <path d="M28 70H372"/><path d="M28 116H372"/><path d="M28 162H372"/><path d="M28 208H372"/><path d="M28 254H372"/><path d="M28 300H372"/><path d="M28 346H372"/><path d="M28 392H372"/>
  </g>
  <g fill="none" stroke="#455468" stroke-width="2.2" stroke-linecap="round">
    <path d="M170 210C160 196 150 186 140 174S126 156 118 140"/>
    <path d="M230 210C240 196 250 186 260 174S274 156 282 140"/>
    <path d="M170 234C160 248 150 258 140 270S126 288 118 306"/>
    <path d="M230 234C240 248 250 258 260 270S274 288 282 306"/>
  </g>
  <g fill="none" stroke="#455468" stroke-width="1" stroke-linecap="round" opacity=".35">
    <path d="M171 212C161 198 151 188 141 176S127 158 119 141"/>
    <path d="M231 212C241 198 251 188 261 176S275 158 283 141"/>
    <path d="M171 232C161 246 151 256 141 268S127 286 119 305"/>
    <path d="M231 232C241 246 251 256 261 268S275 286 283 305"/>
  </g>
  <ellipse cx="200" cy="222" rx="82" ry="34" fill="#FFF7DC" stroke="#DECC9C" stroke-width="1.6" stroke-dasharray="7 5"/>
  {T(200, 229, c, 19, "#2F3C52", 700, rot=-1.2)}
  {T(88, 122, a, 20, "#33405A", 700, rot=-3)}
  <path d="M58 132q10-4 20 0t20 0t20 0" fill="none" stroke="#C9B478" stroke-width="2" stroke-linecap="round"/>
  {T(312, 122, b, 20, "#33405A", 700, rot=2.6)}
  <path d="M282 132q10-4 20 0t20 0t20 0" fill="none" stroke="#C9B478" stroke-width="2" stroke-linecap="round"/>
  {T(88, 330, d, 18, "#33405A", 700, rot=1.8)}
  <path d="M58 340q10-4 20 0t20 0t20 0" fill="none" stroke="#C9B478" stroke-width="2" stroke-linecap="round"/>
  {T(312, 330, g, 18, "#33405A", 700, rot=-2.2)}
  <path d="M282 340q10-4 20 0t20 0t20 0" fill="none" stroke="#C9B478" stroke-width="2" stroke-linecap="round"/>
  <g transform="translate(330 392) rotate(18)">
    <rect x="-42" y="-7" width="70" height="14" rx="3" fill="#F2C94C" stroke="#B98F1D" stroke-width="1.2"/>
    <path d="M28 -7L42 0L28 7Z" fill="#F0DCA8" stroke="#B98F1D" stroke-width="1.2"/>
    <path d="M42 0L36 -2.4V2.4Z" fill="#3B3B3B"/>
  </g>
  <g transform="translate(52 390)" fill="none" stroke="#8C9A7E" stroke-width="2" stroke-linecap="round">
    <path d="M0 -12V12M-12 0H12M-8 -8L8 8M8 -8L-8 8"/>
  </g>
</svg>'''


# ── 02 스케치노트 ─────────────────────────────────────────
def pv_sketchnote(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="스케치노트 스타일 마인드맵 미리보기">
  <rect width="400" height="440" fill="#FFFFFF"/>
  <g fill="none" stroke="#1F2937" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">
    <path d="M160 208C142 188 124 168 104 148"/>
    <path d="M240 208C258 188 276 168 296 148"/>
    <path d="M160 244C142 264 124 284 104 304"/>
    <path d="M240 244C258 264 276 284 296 304"/>
  </g>
  <g fill="#1F2937">
    <path d="M104 148l14 -8l-3 14z"/><path d="M296 148l-14 -8l3 14z"/>
    <path d="M104 304l14 8l-3 -14z"/><path d="M296 304l-14 8l3 -14z"/>
  </g>
  <g transform="rotate(-1.4 200 224)">
    <rect x="118" y="198" width="164" height="54" rx="10" fill="#fff" stroke="#111827" stroke-width="3"/>
    {T(200, 232, c, 19, "#111827", 800)}
  </g>
  <g>
    <rect x="40" y="98" width="104" height="42" rx="8" fill="#FEF3C7" stroke="#111827" stroke-width="2.4"/>
    {T(92, 125, a, 17, "#111827", 800)}
    <circle cx="160" cy="106" r="9" fill="none" stroke="#111827" stroke-width="2.2"/>
    <path d="M160 97v-6M160 115v6M151 106h-6M169 106h6M154 100l-4-4M166 100l4-4M154 112l-4 4M166 112l4 4" stroke="#111827" stroke-width="2" stroke-linecap="round"/>
  </g>
  <g>
    <rect x="256" y="98" width="104" height="42" rx="8" fill="#DBEAFE" stroke="#111827" stroke-width="2.4"/>
    {T(308, 125, b, 17, "#111827", 800)}
    <path d="M268 56h72a6 6 0 016 6v14a6 6 0 01-6 6h-56l-16 12V56z" fill="#fff" stroke="#111827" stroke-width="2.2"/>
  </g>
  <g>
    <rect x="34" y="304" width="132" height="42" rx="8" fill="#DCFCE7" stroke="#111827" stroke-width="2.4"/>
    {T(100, 331, d, 17, "#111827", 800)}
    <path d="M52 366l10 10l20-24" fill="none" stroke="#111827" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  <g>
    <rect x="248" y="304" width="118" height="42" rx="8" fill="#FCE7F3" stroke="#111827" stroke-width="2.4"/>
    {T(307, 331, g, 17, "#111827", 800)}
    <path d="M264 362l6 -12l6 12l12 3l-9 9l2 12l-11 -6l-11 6l2 -12l-9 -9z" fill="none" stroke="#111827" stroke-width="2.2" stroke-linejoin="round"/>
  </g>
  <path d="M356 78q14 10 8 26" fill="none" stroke="#94A3B8" stroke-width="2" stroke-linecap="round" stroke-dasharray="4 6"/>
  {T(366, 66, "!", 20, "#EF4444", 800, rot=12)}
</svg>'''


# ── 03 수채화 ─────────────────────────────────────────────
def pv_watercolor(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="수채화 스타일 마인드맵 미리보기">
  <defs>
    <filter id="wc-b-{uid}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="14"/></filter>
    <filter id="wc-s-{uid}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="6"/></filter>
  </defs>
  <rect width="400" height="440" fill="#FFFDFB"/>
  <g filter="url(#wc-b-{uid})">
    <circle cx="200" cy="222" r="60" fill="#FBE7C2" opacity=".55"/>
    <circle cx="94" cy="112" r="52" fill="#F9C8D6" opacity=".62"/>
    <circle cx="306" cy="112" r="52" fill="#C6D9F5" opacity=".62"/>
    <circle cx="94" cy="336" r="52" fill="#CBE6D0" opacity=".62"/>
    <circle cx="306" cy="336" r="52" fill="#F5E1A4" opacity=".62"/>
  </g>
  <g filter="url(#wc-s-{uid})" fill="#fff" opacity=".35">
    <circle cx="94" cy="112" r="30"/><circle cx="306" cy="112" r="30"/><circle cx="94" cy="336" r="30"/><circle cx="306" cy="336" r="30"/>
  </g>
  <g fill="none" stroke="#B3A0C6" stroke-width="2" opacity=".4" stroke-linecap="round">
    <path d="M174 208C164 194 152 180 140 164"/>
    <path d="M226 208C236 194 248 180 260 164"/>
    <path d="M174 238C164 252 152 266 140 282"/>
    <path d="M226 238C236 252 248 266 260 282"/>
  </g>
  {T(200, 229, c, 19, "#4A4358", 700)}
  {T(94, 118, a, 17, "#54495C", 600)}
  {T(306, 118, b, 17, "#54495C", 600)}
  {T(94, 342, d, 17, "#54495C", 600)}
  {T(306, 342, g, 17, "#54495C", 600)}
  <g fill="#8E7BA6" opacity=".25">
    <circle cx="238" cy="382" r="3"/><circle cx="250" cy="372" r="2"/><circle cx="262" cy="384" r="2.4"/><circle cx="276" cy="374" r="1.8"/>
    <circle cx="62" cy="56" r="2.6"/><circle cx="76" cy="46" r="1.8"/><circle cx="90" cy="58" r="2"/>
  </g>
  <g fill="none" stroke="#8FA88F" stroke-width="1.6" opacity=".45" stroke-linecap="round">
    <path d="M126 392c10-14 22-18 34-18"/><path d="M330 386c-8-12-20-16-32-16"/>
  </g>
</svg>'''


# ── 04 연필 ───────────────────────────────────────────────
def pv_pencil(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="연필 스케치 스타일 마인드맵 미리보기">
  <defs>
    <pattern id="pc-h-{uid}" width="8" height="8" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
      <rect width="8" height="8" fill="#F3F4F2"/><path d="M0 0V8" stroke="#B7BDB6" stroke-width="1.4"/>
    </pattern>
    <pattern id="pc-h2-{uid}" width="11" height="11" patternTransform="rotate(-45)" patternUnits="userSpaceOnUse">
      <rect width="11" height="11" fill="#FAFAF7"/><path d="M0 0V11" stroke="#D4D8D2" stroke-width="1.2"/>
    </pattern>
  </defs>
  <rect width="400" height="440" fill="#FCFCF8"/>
  <g fill="none" stroke="#5B6470" stroke-linecap="round">
    <path d="M168 210C152 188 134 166 116 140" stroke-width="2"/>
    <path d="M169 211C153 189 135 167 117 141" stroke-width="1" opacity=".45"/>
    <path d="M232 210C248 188 266 166 284 140" stroke-width="2"/>
    <path d="M231 211C247 189 265 167 283 141" stroke-width="1" opacity=".45"/>
    <path d="M168 236C152 258 134 280 116 306" stroke-width="2"/>
    <path d="M169 237C153 259 135 281 117 307" stroke-width="1" opacity=".45"/>
    <path d="M232 236C248 258 266 280 284 306" stroke-width="2"/>
    <path d="M231 237C247 259 265 281 283 307" stroke-width="1" opacity=".45"/>
  </g>
  <g>
    <circle cx="200" cy="222" r="74" fill="url(#pc-h-{uid})" stroke="#6B7280" stroke-width="2"/>
    <circle cx="202" cy="223" r="74" fill="none" stroke="#6B7280" stroke-width=".8" opacity=".5"/>
    {T(200, 229, c, 18, "#38414E", 700)}
  </g>
  <g>
    <rect x="42" y="96" width="100" height="46" rx="4" fill="url(#pc-h2-{uid})" stroke="#6B7280" stroke-width="1.8"/>
    <rect x="43.5" y="97.5" width="97" height="43" rx="3" fill="none" stroke="#9AA1A8" stroke-width=".8"/>
    {T(92, 124, a, 16, "#374151", 700)}
  </g>
  <g>
    <rect x="258" y="96" width="100" height="46" rx="4" fill="url(#pc-h2-{uid})" stroke="#6B7280" stroke-width="1.8"/>
    <rect x="259.5" y="97.5" width="97" height="43" rx="3" fill="none" stroke="#9AA1A8" stroke-width=".8"/>
    {T(308, 124, b, 16, "#374151", 700)}
  </g>
  <g>
    <rect x="40" y="296" width="108" height="46" rx="4" fill="url(#pc-h2-{uid})" stroke="#6B7280" stroke-width="1.8"/>
    <rect x="41.5" y="297.5" width="105" height="43" rx="3" fill="none" stroke="#9AA1A8" stroke-width=".8"/>
    {T(94, 324, d, 16, "#374151", 700)}
  </g>
  <g>
    <rect x="252" y="296" width="108" height="46" rx="4" fill="url(#pc-h2-{uid})" stroke="#6B7280" stroke-width="1.8"/>
    <rect x="253.5" y="297.5" width="105" height="43" rx="3" fill="none" stroke="#9AA1A8" stroke-width=".8"/>
    {T(306, 324, g, 16, "#374151", 700)}
  </g>
  <g fill="none" stroke="#6B7280" stroke-width="1.4" stroke-linecap="round" opacity=".55">
    <path d="M320 372c14 6 30 4 42-6"/><path d="M322 378c14 6 30 4 40-6"/>
    <path d="M40 392c12-8 24-10 36-4"/>
  </g>
  <g transform="translate(348 56) rotate(-28)" stroke="#6B7280" stroke-width="1.2" fill="none">
    <rect x="-6" y="-26" width="12" height="52" rx="2" fill="#E8E8E2"/>
    <path d="M-6 26L0 38L6 26Z" fill="#D9D2C4"/>
    <path d="M-6 -26h12v-5h-12z" fill="#B9BCC0"/>
  </g>
</svg>'''


# ── 05 형광펜 ─────────────────────────────────────────────
def pv_highlighter(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="형광펜 공부 노트 스타일 마인드맵 미리보기">
  <rect width="400" height="440" fill="#FFFFFF"/>
  <g stroke="#E8EFF9" stroke-width="1">
    {''.join(f'<path d="M0 {y}H400"/>' for y in range(64, 440, 34))}
  </g>
  <path d="M0 0H400V440H0Z" fill="none"/>
  <g opacity=".55" stroke-linecap="round">
    <path d="M170 206C154 186 138 166 120 142" stroke="#FDE68A" stroke-width="11" fill="none"/>
    <path d="M230 206C246 186 262 166 280 142" stroke="#FBCFE8" stroke-width="11" fill="none"/>
    <path d="M170 240C154 260 138 280 120 304" stroke="#BBF7D0" stroke-width="11" fill="none"/>
    <path d="M230 240C246 260 262 280 280 304" stroke="#BFDBFE" stroke-width="11" fill="none"/>
  </g>
  <g stroke="#64748B" stroke-width="1.4" fill="none" stroke-linecap="round" opacity=".8">
    <path d="M172 207C156 187 140 167 122 143"/>
    <path d="M228 207C244 187 260 167 278 143"/>
    <path d="M172 239C156 259 140 279 122 303"/>
    <path d="M228 239C244 259 260 279 278 303"/>
  </g>
  <rect x="120" y="200" width="160" height="20" fill="#FDE68A" opacity=".9"/>
  {T(200, 218, c, 19, "#1F2937", 800)}
  <rect x="60" y="118" width="76" height="18" fill="#FDE68A" opacity=".85"/>
  {T(98, 133, a, 17, "#1F2937", 700)}
  <rect x="268" y="118" width="76" height="18" fill="#FBCFE8" opacity=".75"/>
  {T(306, 133, b, 17, "#1F2937", 700)}
  <rect x="56" y="320" width="88" height="18" fill="#BBF7D0" opacity=".8"/>
  {T(100, 335, d, 17, "#1F2937", 700)}
  <rect x="260" y="320" width="76" height="18" fill="#BFDBFE" opacity=".85"/>
  {T(298, 335, g, 17, "#1F2937", 700)}
  <g stroke="#1F2937" stroke-width="1.8" fill="none" stroke-linecap="round">
    <path d="M60 366c18-6 36-6 54 0"/><path d="M60 374c18-6 36-6 54 0"/>
    <path d="M286 366c18-6 36-6 54 0"/>
  </g>
  <g transform="translate(348 392) rotate(-12)">
    <rect x="-44" y="-6" width="64" height="13" rx="3" fill="#F472B6"/>
    <path d="M20 -6L34 0L20 6Z" fill="#FBCFE8"/>
    <rect x="-52" y="-4" width="9" height="9" rx="2" fill="#DB2777"/>
  </g>
</svg>'''


# ── 06 칠판 ───────────────────────────────────────────────
def pv_blackboard(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="칠판 분필 스타일 마인드맵 미리보기">
  <defs>
    <filter id="bb-c-{uid}" x="-20%" y="-20%" width="140%" height="140%">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" result="n"/>
      <feDisplacementMap in="SourceGraphic" in2="n" scale="1.4"/>
    </filter>
  </defs>
  <rect width="400" height="440" fill="#1B2620"/>
  <rect x="7" y="7" width="386" height="426" rx="4" fill="#26342D"/>
  <rect x="7" y="7" width="386" height="426" rx="4" fill="none" stroke="#3A4B41" stroke-width="1.6"/>
  <g filter="url(#bb-c-{uid})" fill="none" stroke="#F3EFDF" stroke-linecap="round">
    <path d="M170 206C154 186 138 166 122 144" stroke-width="2.6"/>
    <path d="M230 206C246 186 262 166 278 144" stroke-width="2.6"/>
    <path d="M170 240C154 260 138 280 122 302" stroke-width="2.6"/>
    <path d="M230 240C246 260 262 280 278 302" stroke-width="2.6"/>
    <ellipse cx="200" cy="222" rx="84" ry="36" stroke-width="2.2"/>
    <path d="M120 134c26-6 50-6 74 0" stroke-width="1.4" opacity=".8"/>
    <path d="M262 134c26-6 50-6 74 0" stroke-width="1.4" opacity=".8"/>
  </g>
  {T(200, 229, c, 19, "#FFFDF2", 700)}
  {T(120, 124, a, 17, "#EFEAD8", 600)}
  {T(280, 124, b, 17, "#EFEAD8", 600)}
  {T(120, 326, d, 17, "#EFEAD8", 600)}
  {T(280, 326, g, 17, "#EFEAD8", 600)}
  <g fill="#FFFDF2" opacity=".16">
    <circle cx="70" cy="200" r="2"/><circle cx="330" cy="182" r="1.6"/><circle cx="92" cy="372" r="1.8"/>
    <circle cx="306" cy="366" r="2.2"/><circle cx="200" cy="388" r="1.6"/><circle cx="252" cy="62" r="1.5"/>
  </g>
  <g transform="translate(310 398) rotate(-8)">
    <rect x="-34" y="-5" width="62" height="11" rx="3" fill="#F5F1E2"/>
    <rect x="-34" y="-5" width="20" height="11" rx="3" fill="#E9D9C4"/>
  </g>
  <path d="M62 398c14-8 28-8 42 0" fill="none" stroke="#F3EFDF" stroke-width="1.6" opacity=".6"/>
</svg>'''


# ── 07 유기적 나뭇가지 ────────────────────────────────────
def pv_organic(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="유기적인 나뭇가지 스타일 마인드맵 미리보기">
  <rect width="400" height="440" fill="#FBFDF8"/>
  <g fill="none" stroke="#7FA377" stroke-linecap="round">
    <path d="M200 330C198 296 196 262 196 232" stroke-width="10"/>
    <path d="M196 246C180 214 158 186 132 166" stroke-width="7"/>
    <path d="M198 246C216 212 238 180 262 158" stroke-width="7"/>
    <path d="M197 258C176 254 150 246 122 240" stroke-width="5"/>
    <path d="M199 258C222 252 250 244 278 238" stroke-width="5"/>
    <path d="M200 330C200 356 199 380 198 402" stroke-width="11"/>
  </g>
  <g fill="#A9CEA0" opacity=".85">
    <ellipse cx="150" cy="176" rx="13" ry="6" transform="rotate(-38 150 176)"/>
    <ellipse cx="168" cy="204" rx="12" ry="5.5" transform="rotate(-30 168 204)"/>
    <ellipse cx="246" cy="170" rx="13" ry="6" transform="rotate(38 246 170)"/>
    <ellipse cx="228" cy="200" rx="12" ry="5.5" transform="rotate(30 228 200)"/>
    <ellipse cx="142" cy="248" rx="12" ry="5" transform="rotate(-16 142 248)"/>
    <ellipse cx="258" cy="246" rx="12" ry="5" transform="rotate(16 258 246)"/>
    <ellipse cx="182" cy="308" rx="11" ry="5" transform="rotate(-24 182 308)"/>
    <ellipse cx="216" cy="312" rx="11" ry="5" transform="rotate(24 216 312)"/>
  </g>
  <g fill="#EAF4E6" opacity=".9">
    <circle cx="124" cy="152" r="34"/><circle cx="270" cy="146" r="34"/>
    <circle cx="106" cy="236" r="26"/><circle cx="292" cy="234" r="26"/>
  </g>
  {T(124, 158, a, 15, "#2F5D3A", 700)}
  {T(270, 152, b, 15, "#2F5D3A", 700)}
  {T(106, 242, d, 14, "#2F5D3A", 700)}
  {T(292, 240, g, 14, "#2F5D3A", 700)}
  <rect x="140" y="322" width="120" height="40" rx="20" fill="#FFFFFF" stroke="#C8DFC3" stroke-width="1.6"/>
  {T(200, 348, c, 18, "#264B30", 800)}
  <g fill="none" stroke="#9CC293" stroke-width="2" stroke-linecap="round" opacity=".75">
    <path d="M58 404c8-16 18-20 30-14"/><path d="M72 408c4-12 12-18 24-16"/>
    <path d="M312 406c-8-16-18-20-30-14"/><path d="M298 410c-4-12-12-18-24-16"/>
  </g>
</svg>'''


# ── 08 비주얼 싱킹 ────────────────────────────────────────
def pv_visualthinking(uid, c, n):
    a, b, d, g = n
    return f'''<svg viewBox="0 0 400 440" role="img" aria-label="비주얼 싱킹 스타일 마인드맵 미리보기">
  <rect width="400" height="440" fill="#FFFFFF"/>
  <g stroke="#CBD5E1" stroke-width="2" fill="none" stroke-linecap="round">
    <path d="M162 206C148 188 134 170 120 152"/>
    <path d="M238 206C252 188 266 170 280 152"/>
    <path d="M162 242C148 260 134 278 120 296"/>
    <path d="M238 242C252 260 266 278 280 296"/>
  </g>
  <g fill="#94A3B8">
    <circle cx="120" cy="152" r="3.2"/><circle cx="280" cy="152" r="3.2"/>
    <circle cx="120" cy="296" r="3.2"/><circle cx="280" cy="296" r="3.2"/>
  </g>
  <rect x="124" y="196" width="152" height="56" rx="16" fill="#0F172A"/>
  {T(200, 231, c, 19, "#FFFFFF", 700)}
  <g>
    <rect x="34" y="72" width="116" height="84" rx="14" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.6"/>
    {T(92, 142, a, 15, "#1D4ED8", 700)}
    <g fill="#2563EB">
      <circle cx="64" cy="94" r="4.4"/><circle cx="79" cy="94" r="4.4"/><circle cx="94" cy="94" r="4.4"/><circle cx="109" cy="94" r="4.4"/>
    </g>
    <g fill="#93C5FD"><circle cx="72" cy="108" r="3.6"/><circle cx="87" cy="108" r="3.6"/><circle cx="102" cy="108" r="3.6"/></g>
  </g>
  <g>
    <rect x="252" y="72" width="116" height="84" rx="14" fill="#FEF3C7" stroke="#FCD34D" stroke-width="1.6"/>
    {T(310, 142, b, 15, "#92400E", 700)}
    <g fill="#F59E0B"><circle cx="289" cy="96" r="6.4"/><circle cx="304" cy="96" r="6.4"/><circle cx="319" cy="96" r="6.4"/></g>
    <path d="M334 90h9M338.5 85.5v9" stroke="#B45309" stroke-width="2.4" stroke-linecap="round"/>
  </g>
  <g>
    <rect x="28" y="286" width="124" height="84" rx="14" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.6"/>
    {T(90, 356, d, 15, "#065F46", 700)}
    <path d="M90 300l15 26H75z" fill="#34D399" opacity=".45"/>
    <path d="M56 313h68" stroke="#059669" stroke-width="2" stroke-dasharray="5 5"/>
    <circle cx="90" cy="308" r="3.4" fill="#047857"/>
  </g>
  <g>
    <rect x="248" y="286" width="124" height="84" rx="14" fill="#FDF2F8" stroke="#F9A8D4" stroke-width="1.6"/>
    {T(310, 356, g, 15, "#9D174D", 700)}
    <rect x="281" y="302" width="24" height="24" rx="4" fill="none" stroke="#DB2777" stroke-width="2.2"/>
    <rect x="312" y="302" width="13" height="24" rx="3" fill="#FBCFE8"/>
    <path d="M289 314h8M293 310v8" stroke="#DB2777" stroke-width="2" stroke-linecap="round"/>
  </g>
  <path d="M162 386h76" stroke="#E2E8F0" stroke-width="2"/>
  {T(200, 404, "그림으로 생각하기", 13, "#94A3B8", 600)}
</svg>'''


PREVIEW = {
    "handwritten": pv_handwritten,
    "sketchnote": pv_sketchnote,
    "watercolor": pv_watercolor,
    "pencil": pv_pencil,
    "highlighter": pv_highlighter,
    "blackboard": pv_blackboard,
    "organic": pv_organic,
    "visualthinking": pv_visualthinking,
}


# ── 스타일 미니 스와치(00번 페이지) ───────────────────────
def sw_handwritten():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><rect width="132" height="84" rx="10" fill="#FFFCF0"/><path d="M12 34H120M12 56H120" stroke="#EFE3C6"/><text x="66" y="46" font-size="20" font-weight="700" fill="#33405A" text-anchor="middle" font-family="Paperlogy, sans-serif" transform="rotate(-2 66 46)">손글씨</text><path d="M36 60q12-5 24 0t24 0" stroke="#C9B478" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'''


def sw_sketchnote():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><rect width="132" height="84" rx="10" fill="#fff"/><rect x="20" y="26" width="92" height="34" rx="8" fill="#FEF3C7" stroke="#111827" stroke-width="2.4"/><text x="66" y="49" font-size="18" font-weight="800" fill="#111827" text-anchor="middle" font-family="Paperlogy, sans-serif">손그림</text><path d="M108 70l10-10M112 74l8-4" stroke="#111827" stroke-width="2.4" stroke-linecap="round"/></svg>'''


def sw_watercolor():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><defs><filter id="sw-w"><feGaussianBlur stdDeviation="7"/></filter></defs><rect width="132" height="84" rx="10" fill="#FFFDFA"/><g filter="url(#sw-w)"><circle cx="52" cy="42" r="26" fill="#F9CAD8" opacity=".7"/><circle cx="82" cy="44" r="24" fill="#C9DCF7" opacity=".7"/><circle cx="68" cy="30" r="16" fill="#FDE9C9" opacity=".7"/></g><text x="66" y="48" font-size="18" font-weight="700" fill="#54495C" text-anchor="middle" font-family="Paperlogy, sans-serif">수채</text></svg>'''


def sw_pencil():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><defs><pattern id="sw-p" width="7" height="7" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><rect width="7" height="7" fill="#F3F4F2"/><path d="M0 0V7" stroke="#B7BDB6" stroke-width="1.3"/></pattern></defs><rect width="132" height="84" rx="10" fill="#FCFCF8"/><circle cx="66" cy="42" r="27" fill="url(#sw-p)" stroke="#6B7280" stroke-width="1.6"/><text x="66" y="48" font-size="18" font-weight="700" fill="#38414E" text-anchor="middle" font-family="Paperlogy, sans-serif">연필</text></svg>'''


def sw_highlighter():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><rect width="132" height="84" rx="10" fill="#fff"/><g stroke="#E8EFF9">{}</g><rect x="22" y="34" width="88" height="17" fill="#FDE68A" opacity=".9"/><text x="66" y="48" font-size="18" font-weight="800" fill="#1F2937" text-anchor="middle" font-family="Paperlogy, sans-serif">형광펜</text></svg>'''.format("".join(f'<path d="M0 {y}H132"/>' for y in (20, 34, 48, 62, 76)))


def sw_blackboard():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><rect width="132" height="84" rx="10" fill="#1B2620"/><rect x="5" y="5" width="122" height="74" rx="6" fill="#26342D"/><ellipse cx="66" cy="42" rx="44" ry="21" fill="none" stroke="#F3EFDF" stroke-width="1.8"/><text x="66" y="49" font-size="18" font-weight="700" fill="#FFFDF2" text-anchor="middle" font-family="Paperlogy, sans-serif">칠판</text></svg>'''


def sw_organic():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><rect width="132" height="84" rx="10" fill="#FBFDF8"/><path d="M66 78C66 58 66 44 66 34" stroke="#7FA377" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M66 44C56 34 48 28 38 24" stroke="#7FA377" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M66 44C76 34 84 28 94 24" stroke="#7FA377" stroke-width="5" fill="none" stroke-linecap="round"/><ellipse cx="36" cy="22" rx="9" ry="4" transform="rotate(-32 36 22)" fill="#A9CEA0"/><ellipse cx="96" cy="22" rx="9" ry="4" transform="rotate(32 96 22)" fill="#A9CEA0"/><circle cx="66" cy="54" r="16" fill="#fff" stroke="#C8DFC3" stroke-width="1.4"/><text x="66" y="59" font-size="13" font-weight="700" fill="#2F5D3A" text-anchor="middle" font-family="Paperlogy, sans-serif">나뭇가지</text></svg>'''


def sw_visualthinking():
    return '''<svg viewBox="0 0 132 84" aria-hidden="true"><rect width="132" height="84" rx="10" fill="#fff"/><circle cx="34" cy="30" r="13" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1.4"/><circle cx="34" cy="30" r="4" fill="#2563EB"/><path d="M96 18l13 22H83z" fill="#FEF3C7" stroke="#FCD34D" stroke-width="1.4"/><circle cx="96" cy="34" r="4" fill="#F59E0B"/><rect x="88" y="50" width="18" height="18" rx="3" fill="#ECFDF5" stroke="#6EE7B7" stroke-width="1.4"/><text x="40" y="66" font-size="14" font-weight="700" fill="#0F172A" font-family="Paperlogy, sans-serif" text-anchor="middle">그림</text><path d="M52 60h20" stroke="#CBD5E1" stroke-width="2"/></svg>'''


SWATCH = {
    "handwritten": sw_handwritten,
    "sketchnote": sw_sketchnote,
    "watercolor": sw_watercolor,
    "pencil": sw_pencil,
    "highlighter": sw_highlighter,
    "blackboard": sw_blackboard,
    "organic": sw_organic,
    "visualthinking": sw_visualthinking,
}


# ─────────────────────────── 내용 ───────────────────────────
STYLES = [
    ("handwritten", "자연스러운 손글씨", "아이 손글씨처럼 편안한 공책 느낌"),
    ("sketchnote", "손그림과 필기 중심", "낙서·화살표로 설명하는 그림 필기"),
    ("watercolor", "수채화 감성", "색이 번지는 부드러운 분위기"),
    ("pencil", "연필 스케치", "회색 연필선의 차분한 스케치"),
    ("highlighter", "형광펜 공부 노트", "중요한 곳에 줄 그은 공책"),
    ("blackboard", "칠판과 분필", "짙은 칠판에 흰 분필 글씨"),
    ("organic", "유기적인 나뭇가지 구조", "줄기에서 가지가 뻗는 구조"),
    ("visualthinking", "그림을 활용한 개념 시각화", "도형·아이콘으로 생각을 세우기"),
]
STYLE_INFO = {k: (n, d) for k, n, d in STYLES}

PAGES = [
    dict(
        no="00", kicker="시작하기", title="한눈에 보는 /mindmap 8가지 스타일",
        nav="스타일 가이드", group="가이드",
        guide="같은 내용도 스타일을 바꾸면 완전히 다른 그림이 나옵니다. 초1 수업에 쓸 8가지를 골라 두었으니, 오늘 수업에 맞는 것 하나만 고르면 됩니다.",
        kind="guide",
    ),
    dict(
        no="01", kicker="국어 · 1학년 1학기", title="자음과 모음 (ㄱㄴㄷ)",
        nav="국어 · 자음과 모음", group="국어",
        guide="ㄱ, ㄴ, ㄷ을 소리 내어 보고, 모음과 만나 글자가 되는 순간을 한 장에 담습니다.",
        style="handwritten", center="자음과 모음",
        labels=("ㄱㄴㄷ", "ㅏㅑㅓ", "가·나·다", "내 이름"),
        concept=[
            "자음 14개(ㄱ~ㅎ), 모음 10개(ㅏ~ㅣ) — 이름과 모양을 함께 익혀요.",
            "ㄱ은 목이 막혔다 터지는 소리, ㅏ는 입을 크게 벌리는 소리.",
            "ㄱ + ㅏ = 가. 자음과 모음이 만나면 글자가 돼요.",
            "내 이름의 첫 글자에서 오늘 배운 자음을 찾아봐요.",
        ],
        tip="입 모양 거울을 나눠 주고 ㅏ·ㅓ·ㅗ·ㅜ를 거울로 확인하면 10분이면 끝납니다.",
        prompt="""/mindmap handwritten 초1 국어 · 자음과 모음(ㄱㄴㄷ)

초등학교 1학년이 처음 한글을 배우는 수업에 쓸 마인드맵을 그려 주세요.

[가운데 주제]
- '자음과 모음'을 가장 크게 놓아 주세요.

[뻗을 가지 5개]
1. ㄱㄴㄷ 자음 — ㄱ, ㄴ, ㄷ을 큼직하게 하나씩
2. ㅏㅑㅓㅕ 모음 — 입 모양이 옆으로 벌어지는 소리
3. 자음과 모음이 만나면 — ㄱ + ㅏ = 가
4. 내 이름 첫 글자 찾기
5. 몸으로 ㄱㄴㄷ 만들기

[초1 눈높이]
- 한 줄에 8자 안쪽, 아이가 아는 쉬운 낱말만 쓰고 어려운 한자어는 쓰지 마세요.
- 설명은 그림으로: 입 모양, 손가락, 얼굴 표정처럼 단순한 선 그림을 넣어 주세요.
- 색은 4가지 안쪽으로 아껴 쓰고, 글씨는 멀리서도 읽히게 크게 써 주세요.

[스타일]
- 자연스러운 손글씨: 크레용으로 쓴 듯 삐뚤빼뚤한 선, 크림색 종이 질감, 연필 밑그림이 살짝 보이게.
- 비율은 3:4 세로, 가장자리 여백은 넉넉하게.""",
    ),
    dict(
        no="02", kicker="국어 · 1학년 1학기", title="받침 없는 낱말 만들기",
        nav="국어 · 받침 없는 낱말", group="국어",
        guide="모음으로 끝나는 글자(나, 다, 고)로 낱말을 만들어 보는 시간입니다.",
        style="sketchnote", center="받침 없는 낱말",
        labels=("한 글자", "두 글자", "첫소리", "짝짓기"),
        concept=[
            "받침이 없으면 글자가 모음으로 끝나요 — 나, 다, 고, 모.",
            "자음과 모음을 합치면 한 글자: ㄴ + ㅏ = 나.",
            "두 글자가 모이면 낱말: 나 + 비 = 나비.",
            "그림을 보고 첫 글자를 찾으면 읽기가 저절로 돼요.",
        ],
        tip="글자 블록을 돌려 '나 → 다 → 고'로 바꿔 보게 하면 아이들이 먼저 웃습니다.",
        prompt="""/mindmap sketchnote 초1 국어 · 받침 없는 낱말 만들기

초등학교 1학년이 받침 없는 글자로 낱말을 만드는 놀이에 쓸 마인드맵을 그려 주세요.

[가운데 주제]
- '받침 없는 낱말'을 크게 쓰고, 그 아래에 '나 · 나비' 예시를 나란히 놓아 주세요.

[뻗을 가지 4개]
1. 한 글자 — 나, 다, 고, 모 (모음으로 끝나는 글자)
2. 두 글자 낱말 — 나비, 다리, 모자, 우유
3. 첫소리 찾기 — 그림을 보고 첫 글자 고르기
4. 그림과 짝짓기 — 낱말 카드와 그림 연결하기

[초1 눈높이]
- 낱말은 아이가 매일 보는 것(나비, 모자, 우유, 다리)만 골라 주세요.
- 글자 하나하나를 크게 쓰고, 낱말마다 옆에 작은 그림을 붙여 주세요.
- 어려운 설명 대신 '모음으로 끝나면 받침이 없어요' 한 문장만 넣어 주세요.

[스타일]
- 손그림과 필기 중심: 굵은 마커 선, 화살표, 동그라미 강조, 칠판에 낙서하듯 자유로운 배치.
- 검정 선에 포인트 색 2~3가지만 쓰고, 글씨는 큼직하게.
- 비율은 3:4 세로.""",
    ),
    dict(
        no="03", kicker="수학 · 1학년 1학기", title="1~9 수 세기와 모으기·가르기",
        nav="수학 · 1~9 수 세기", group="수학",
        guide="수는 세는 것에서 시작해, 모으고 가르면 더해지고 빼진다는 걸 몸으로 익힙니다.",
        style="visualthinking", center="1~9 수",
        labels=("수만큼 놓기", "모으기", "가르기", "하나 더"),
        concept=[
            "1부터 9까지 세고, 수만큼 물건을 놓을 수 있어요.",
            "2와 3을 모으면 5 — 손가락 두 개와 세 개.",
            "5는 2와 3으로 갈라져요(가르기).",
            "5 다음은 6, 5 앞은 4 — 하나 더, 하나 덜.",
        ],
        tip="바둑돌을 접시 두 개에 나눠 담는 놀이로 모으기와 가르기를 한 번에 보여 주세요.",
        prompt="""/mindmap visualthinking 초1 수학 · 1~9 수 세기와 모으기·가르기

초등학교 1학년 수학 시간, 9까지의 수를 세고 모으고 가르는 개념을 잡는 마인드맵을 그려 주세요.

[가운데 주제]
- '1~9 수'를 가운데에 크게 놓아 주세요.

[뻗을 가지 5개]
1. 1부터 9까지 세기 — 점 9개를 하나씩 짚으며
2. 수만큼 놓기 — 숫자와 같은 수의 블록
3. 모으기 — 2와 3을 모으면 5
4. 가르기 — 5는 2와 3
5. 하나 더 · 하나 덜 — 5 다음은 6, 5 앞은 4

[초1 눈높이]
- 숫자는 손가락, 바둑돌, 블록 그림으로 바꿔 보여 주세요.
- 계산식 기호보다 '모으면', '가르면' 같은 말을 먼저 쓰고, 식은 작게 곁들여 주세요.
- 한 화면에 5가지만 담고, 같은 수는 같은 색으로 표시해 아이가 눈으로 따라가게 해 주세요.

[스타일]
- 그림을 활용한 개념 시각화: 도형과 아이콘, 화살표로 흐름을 보여 주고 글씨는 짧게.
- 색은 파랑·주황·초록 3가지 중심, 배경은 흰색.
- 비율은 3:4 세로.""",
    ),
    dict(
        no="04", kicker="수학 · 1학년 1학기", title="여러 가지 모양 (네모·세모·동그라미)",
        nav="수학 · 여러 가지 모양", group="수학",
        guide="교실 안 물건에서 모양을 찾으면, 수학이 갑자기 가까워집니다.",
        style="highlighter", center="여러 가지 모양",
        labels=("네모", "세모", "동그라미", "교실에서"),
        concept=[
            "네모는 꼭짓점 4개, 세모는 3개, 동그라미는 뾰족한 곳이 없어요.",
            "네모: 창문·책·칠판 / 세모: 지붕·삼각김밥 / 동그라미: 시계·공.",
            "모양을 세어 보고, 같은 모양끼리 모아 봐요.",
            "네모·세모·동그라미로 집과 자동차를 그릴 수 있어요.",
        ],
        tip="모양 카드를 들고 교실을 한 바퀴 돌며 '찾았다!' 놀이를 하면 20분이 지나갑니다.",
        prompt="""/mindmap highlighter 초1 수학 · 여러 가지 모양(네모·세모·동그라미)

초등학교 1학년이 네모, 세모, 동그라미를 찾고 구별하는 수업에 쓸 마인드맵을 그려 주세요.

[가운데 주제]
- '여러 가지 모양'을 가운데에 크게 놓아 주세요.

[뻗을 가지 5개]
1. 네모 — 꼭짓점 4개, 창문·책·칠판
2. 세모 — 꼭짓점 3개, 지붕·삼각김밥
3. 동그라미 — 뾰족한 곳이 없어요, 시계·공
4. 교실에서 찾기 — 우리 교실의 네모·세모·동그라미 물건
5. 모양으로 그리기 — 네모·세모·동그라미로 집과 자동차

[초1 눈높이]
- 모양 옆에 실제 사물 그림을 꼭 붙이고, 꼭짓점은 점으로 콕콕 찍어 보여 주세요.
- '변', '꼭짓점' 같은 말은 그림과 함께 한 번만, 설명은 두 문장을 넘기지 마세요.
- 색은 모양마다 하나씩 정해 아이가 색으로도 구별하게 해 주세요.

[스타일]
- 형광펜 공부 노트: 흰 공책 줄, 노랑·분홍·초록 형광펜으로 중요한 곳을 칠하고 볼펜 글씨로.
- 글씨는 크게, 형광펜은 글자 뒤에만.
- 비율은 3:4 세로.""",
    ),
    dict(
        no="05", kicker="바른생활 · 1학년 1학기", title="인사 예절과 약속",
        nav="바른생활 · 인사 예절", group="통합교과",
        guide="인사는 말이 아니라 습관이라서, 상황을 그림으로 보여 주면 몸이 먼저 기억합니다.",
        style="pencil", center="인사와 약속",
        labels=("만날 때", "고마워요", "미안해요", "우리 약속"),
        concept=[
            "만날 때 \"안녕하세요\", 헤어질 때 \"안녕히 계세요\".",
            "고마우면 \"고마워요\", 미안하면 \"미안해요\" — 이유도 한마디.",
            "눈을 보고, 허리를 펴고, 밝은 목소리로 인사해요.",
            "우리 반 약속 3가지를 함께 정하고 지켜 봐요.",
        ],
        tip="상황 카드를 뽑아 짝끼리 역할놀이를 하면, 조용한 아이도 한 번은 말하게 됩니다.",
        prompt="""/mindmap pencil 초1 바른생활 · 인사 예절과 약속

초등학교 1학년 바른생활 시간, 인사 예절과 우리 반 약속을 배우는 마인드맵을 그려 주세요.

[가운데 주제]
- '인사와 약속'을 가운데에 놓고, 아이 얼굴 두 개가 인사하는 그림을 곁들여 주세요.

[뻗을 가지 5개]
1. 만나고 헤어질 때 — 아침에 만나면, 집에 갈 때
2. 고마워요 — 도와줬을 때
3. 미안해요 — 실수했을 때
4. 눈 보고 바른 자세로 — 인사하는 모습
5. 우리 반 약속 3가지 — 스스로 정한 약속

[초1 눈높이]
- 상황 그림(아침에 만나기, 친구에게 사과하기)을 넣고, 말풍선에 실제 대사 '안녕, 좋은 아침이야!'를 그대로 써 주세요.
- 설명은 한 문장씩, 아이가 학교에서 겪는 일로만 예를 들어 주세요.
- 색은 연한 살구색·하늘색 두 가지만 써서 차분하게.

[스타일]
- 연필 스케치: 회색 연필선, 살짝 비뚤어진 선, 색연필 한두 색만 살짝.
- 배경은 크림색 종이, 여백 넉넉히.
- 비율은 3:4 세로.""",
    ),
    dict(
        no="06", kicker="슬기로운생활 · 1학년", title="사계절의 변화",
        nav="슬기로운생활 · 사계절", group="통합교과",
        guide="한 해 동안 우리 주변이 어떻게 달라지는지, 계절마다 한 칸씩 그려 봅니다.",
        style="watercolor", center="사계절",
        labels=("봄", "여름", "가을", "겨울"),
        concept=[
            "봄: 꽃과 새싹 / 여름: 뜨거운 해와 비 / 가을: 단풍과 열매 / 겨울: 눈과 추위.",
            "계절마다 입는 옷과 먹는 음식이 달라요.",
            "계절마다 놀이도 달라요 — 소풍, 물놀이, 낙엽, 눈사람.",
            "오늘 날씨가 어느 계절인지 아이들과 확인해 봐요.",
        ],
        tip="계절 그림을 네 칸으로 나눠 벽에 붙이고, 그날 본 것을 하나씩 붙이면 한 해 기록이 됩니다.",
        prompt="""/mindmap watercolor 초1 슬기로운생활 · 사계절의 변화

초등학교 1학년 슬기로운생활 시간, 봄·여름·가을·겨울의 변화를 배우는 마인드맵을 그려 주세요.

[가운데 주제]
- '사계절'을 가운데에 놓고, 네 계절이 둥글게 둘러싸는 모양으로 그려 주세요.

[뻗을 가지 4개]
1. 봄 — 꽃, 새싹, 따뜻한 바람
2. 여름 — 뜨거운 햇빛, 비, 시원한 물놀이
3. 가을 — 단풍, 열매, 높은 하늘
4. 겨울 — 눈, 고드름, 두꺼운 옷

[초1 눈높이]
- 계절마다 아이가 하는 일을 하나씩 넣어 주세요(봄 소풍, 여름 물놀이, 가을 낙엽 밟기, 겨울 눈사람).
- 색으로 계절을 느끼게 해 주세요: 봄 연분홍, 여름 파랑, 가을 주황, 겨울 하늘색.
- 글씨는 짧게, 그림이 먼저 보이게 해 주세요.

[스타일]
- 수채화: 색이 살짝 번진 부드러운 배경, 얇은 붓선, 여백을 많이 둔 그림.
- 사진이 아니라 그림으로, 아이 그림책 같은 분위기.
- 비율은 3:4 세로.""",
    ),
    dict(
        no="07", kicker="슬기로운생활 · 1학년", title="우리 동네와 직업",
        nav="슬기로운생활 · 우리 동네", group="통합교과",
        guide="내가 사는 동네를 펼쳐 놓으면, 그 안에서 일하는 사람들이 보입니다.",
        style="organic", center="우리 동네",
        labels=("학교", "시장", "병원", "공원"),
        concept=[
            "우리 동네에는 학교, 도서관, 시장, 병원, 공원이 있어요.",
            "그곳에서 선생님, 사서, 의사, 소방관, 경찰관이 일해요.",
            "그 일이 없으면 어떤 일이 생길지 생각해 봐요.",
            "내가 되고 싶은 직업과 그 이유를 말해 봐요.",
        ],
        tip="동네 그림 지도 위에 직업 그림을 붙이는 활동으로 이어 가면 좋습니다.",
        prompt="""/mindmap organic 초1 슬기로운생활 · 우리 동네와 직업

초등학교 1학년 슬기로운생활 시간, 우리 동네의 장소와 그곳에서 일하는 사람을 배우는 마인드맵을 그려 주세요.

[가운데 주제]
- '우리 동네'를 아래쪽에 놓고, 나무줄기처럼 위로 가지가 뻗게 해 주세요.

[뻗을 가지 4개]
1. 학교 — 선생님
2. 시장 — 가게 주인
3. 병원 — 의사, 간호사
4. 공원 — 관리하시는 분, 소방관·경찰관

[초1 눈높이]
- 장소 그림과 그곳에서 일하는 사람 그림을 나란히 붙여 주세요.
- 직업 이름은 쉬운 말로: 선생님, 사서, 의사, 소방관, 경찰관.
- '왜 필요한가'를 한 줄씩만 넣어 아이가 말로 설명할 수 있게 해 주세요.

[스타일]
- 유기적인 나뭇가지: 굵은 줄기에서 가지가 자연스럽게 뻗고, 가지 끝에 잎처럼 이름표.
- 초록 계열 중심에 나무 질감, 배경은 아주 연한 미색.
- 비율은 3:4 세로.""",
    ),
    dict(
        no="08", kicker="즐거운생활 · 1학년", title="동물 흉내와 리듬 놀이",
        nav="즐거운생활 · 동물 흉내", group="통합교과",
        guide="몸으로 흉내 내고 손뼉으로 장단을 맞추면, 즐거운 생활이 제일 즐거워집니다.",
        style="blackboard", center="동물 흉내",
        labels=("야옹", "깡충", "손뼉", "같이"),
        concept=[
            "동물 소리: 야옹, 멍멍, 개굴개굴, 짹짹.",
            "동물 움직임: 토끼 깡충, 코끼리 느릿느릿, 새 팔랑팔랑.",
            "빠르게·느리게, 크게·작게로 몸을 바꿔 봐요.",
            "손뼉과 발구르기로 친구와 리듬을 맞춰 봐요.",
        ],
        tip="'동물이 되어 보자' 신호에 아이들이 멈추는 규칙을 먼저 정하면 교실이 정리됩니다.",
        prompt="""/mindmap blackboard 초1 즐거운생활 · 동물 흉내와 리듬 놀이

초등학교 1학년 즐거운생활 시간, 동물 흉내와 리듬 놀이를 안내하는 마인드맵을 그려 주세요.

[가운데 주제]
- '동물 흉내'를 가운데에 크게 쓰고, 분필로 그린 듯한 동그라미로 감싸 주세요.

[뻗을 가지 5개]
1. 동물 소리 — 야옹, 멍멍, 개굴개굴
2. 동물 움직임 — 토끼 깡충, 코끼리 느릿느릿, 새 팔랑팔랑
3. 빠르게·느리게 — 같은 동작을 빠르게, 느리게
4. 손뼉 리듬 — 손뼉, 발구르기, 무릎 치기
5. 친구와 함께 — 둘씩 짝지어 리듬 맞추기

[초1 눈높이]
- 동작은 그림으로, 소리는 말풍선으로 보여 주세요.
- 아이가 몸으로 따라 할 수 있는 동작만 3개까지.
- 글씨는 칠판에 쓴 것처럼 크고 또박또박, 설명문은 넣지 마세요.

[스타일]
- 칠판과 분필: 짙은 초록 칠판, 흰 분필 글씨, 분필 가루가 살짝, 손으로 그린 듯한 원과 화살표.
- 색 분필은 노랑·주황 한두 개만 포인트로.
- 비율은 3:4 세로.""",
    ),
]


# ─────────────────────────── CSS ───────────────────────────
CSS = r"""
@font-face{font-family:'Paperlogy';src:url('fonts/Paperlogy-4Regular.woff') format('woff');font-weight:400;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('fonts/Paperlogy-6SemiBold.woff') format('woff');font-weight:600;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('fonts/Paperlogy-7Bold.woff') format('woff');font-weight:700;font-style:normal;font-display:swap}
@font-face{font-family:'Paperlogy';src:url('fonts/Paperlogy-8ExtraBold.woff') format('woff');font-weight:800;font-style:normal;font-display:swap}
:root{
  --bg:#FFFFFF;--paper:#F8FAFC;--ink:#0F172A;--ink2:#334155;--muted:#64748B;
  --line:#E2E8F0;--line2:#EDF2F7;--blue:#2563EB;--blue-deep:#1D4ED8;--blue-soft:#EFF6FF;--blue-line:#BFDBFE;
  --sidebar:300px;color-scheme:light;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Paperlogy','Pretendard',-apple-system,BlinkMacSystemFont,'Malgun Gothic',sans-serif;font-size:17px;line-height:1.7;letter-spacing:-.012em;-webkit-font-smoothing:antialiased}
b,strong{font-weight:700}
p{margin:0}
button{font:inherit;color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
a{color:inherit;text-decoration:none}
:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
[hidden]{display:none!important}

/* 상단 바 (모바일) */
.topbar{display:none}
.scrim{display:none}

/* 사이드바 */
.app{display:grid;grid-template-columns:var(--sidebar) minmax(0,1fr);min-height:100dvh}
.sidebar{position:sticky;top:0;height:100dvh;display:flex;flex-direction:column;min-width:0;background:var(--paper);border-right:1px solid var(--line)}
.brand{padding:26px 22px 18px;border-bottom:1px solid var(--line)}
.brand b{display:block;font-size:20px;font-weight:800;line-height:1.32;letter-spacing:-.035em}
.brand span{display:block;margin-top:8px;font-size:12.5px;color:var(--muted);letter-spacing:.01em}
nav.toc{padding:10px 12px 18px;overflow-y:auto;flex:1;min-height:0;scrollbar-width:thin;scrollbar-color:#CBD5E1 transparent}
.nav-sep{font-size:11.5px;font-weight:700;letter-spacing:.14em;color:#94A3B8;padding:14px 14px 4px}
.nav-item{display:flex;gap:12px;align-items:flex-start;padding:10px 13px;border-radius:12px;border:1px solid transparent;color:#475569;font-size:15.5px;line-height:1.42;word-break:keep-all;transition:background .15s,color .15s}
.nav-item .n{flex:0 0 auto;font-weight:700;font-variant-numeric:tabular-nums;color:#94A3B8}
.nav-item:hover{background:#fff;color:var(--ink)}
.nav-item.on{background:#fff;border-color:var(--line);color:var(--ink);box-shadow:0 2px 8px rgba(15,23,42,.05)}
.nav-item.on .n{color:var(--blue)}
.side-foot{border-top:1px solid var(--line);padding:14px 20px calc(16px + env(safe-area-inset-bottom))}
.prog{display:flex;align-items:baseline;justify-content:space-between;font-size:14px;color:var(--ink2)}
.prog b{font-size:16px;color:var(--blue-deep);font-variant-numeric:tabular-nums}
.bar{height:6px;border-radius:99px;background:#E2E8F0;margin-top:9px;overflow:hidden}
.bar i{display:block;height:100%;width:11.1%;background:var(--blue);border-radius:99px;transition:width .3s}
.side-note{margin-top:12px;font-size:12.5px;line-height:1.55;color:#94A3B8;word-break:keep-all}

/* 본문 */
main{min-width:0;background:#fff;padding:46px 54px 70px}
.page{display:none;max-width:1000px;margin:0 auto}
.page.on{display:block;animation:fade .22s ease}
@keyframes fade{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.p-head{display:grid;grid-template-columns:auto minmax(0,1fr);gap:20px 22px;align-items:start}
.pnum{font-size:clamp(52px,5vw,72px);line-height:.95;font-weight:800;letter-spacing:-.05em;color:var(--blue);padding-top:4px;font-variant-numeric:tabular-nums}
.p-body{min-width:0}
.kicker{margin:0 0 8px;font-size:14px;font-weight:600;letter-spacing:.02em;color:var(--blue-deep)}
h1{margin:0;font-size:clamp(28px,3.2vw,44px);line-height:1.2;font-weight:800;letter-spacing:-.04em;word-break:keep-all;text-wrap:balance;outline:none}
h1:focus,h1:focus-visible{outline:none}
h1 .nw{white-space:nowrap}
.guide{margin-top:12px;font-size:clamp(16px,.4vw + 14px,18.5px);line-height:1.72;color:var(--ink2);max-width:38em;word-break:keep-all}
.style-row{display:flex;flex-wrap:wrap;align-items:center;gap:8px 10px;margin-top:16px}
.style-chip{display:inline-flex;align-items:center;gap:8px;padding:7px 14px;border-radius:999px;background:var(--blue-soft);border:1px solid var(--blue-line);color:var(--blue-deep);font-size:14.5px;font-weight:700;white-space:nowrap}
.style-chip .dot{width:6px;height:6px;border-radius:50%;background:var(--blue)}
.style-desc{font-size:14.5px;color:var(--muted)}

/* 카드 */
.cards{display:grid;grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr);gap:18px;margin-top:26px;align-items:stretch}
.card{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px 22px;min-width:0;display:flex;flex-direction:column}
.card.concept{background:var(--paper)}
.card h2{margin:0 0 14px;font-size:14px;font-weight:700;letter-spacing:.02em;color:var(--muted);display:flex;align-items:center;gap:8px}
.card h2::before{content:"";width:4px;height:15px;border-radius:2px;background:var(--blue)}
.concept ul{list-style:none;margin:0;padding:0;display:grid;gap:13px;flex:1}
.concept li{position:relative;padding-left:22px;font-size:16.5px;line-height:1.65;color:var(--ink2);word-break:keep-all}
.concept li::before{content:"";position:absolute;left:4px;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--blue);opacity:.5}
.tip{margin-top:18px;padding:13px 15px;border-radius:12px;background:#fff;border:1px dashed #CBD5E1;font-size:14.5px;line-height:1.62;color:#475569;word-break:keep-all}
.tip b{display:block;margin-bottom:3px;font-size:12.5px;letter-spacing:.04em;color:var(--blue-deep)}
.card.preview{padding:14px;justify-content:center;background:#fff}
.card.preview svg{display:block;width:100%;height:auto;border-radius:12px;border:1px solid var(--line2)}
.pcap{margin-top:9px;font-size:12.5px;color:#94A3B8;text-align:center;letter-spacing:.01em}

/* 프롬프트 */
.pblk{margin-top:22px;border:1px solid var(--line);border-radius:20px;overflow:hidden;background:#fff}
.pbar{display:flex;align-items:center;justify-content:space-between;gap:14px;padding:13px 18px;background:var(--paper);border-bottom:1px solid var(--line)}
.pbar .plabel{display:flex;align-items:center;gap:9px;font-size:14.5px;font-weight:700;color:var(--ink2);min-width:0}
.pbar .plabel i{width:8px;height:8px;border-radius:50%;background:var(--blue);flex:0 0 auto}
.btn-copy{display:inline-flex;align-items:center;gap:8px;min-height:46px;padding:10px 20px;border-radius:12px;border:1px solid var(--blue-deep);background:linear-gradient(150deg,#3B82F6,#2563EB 46%,#1D4ED8);color:#fff;font-size:16px;font-weight:700;letter-spacing:-.02em;box-shadow:0 10px 22px -12px rgba(37,99,235,.8),inset 0 1px 0 rgba(255,255,255,.35);transition:transform .15s}
.btn-copy:hover{transform:translateY(-1px)}
.btn-copy:active{transform:translateY(1px)}
.btn-copy.done{background:linear-gradient(150deg,#22C55E,#16A34A);border-color:#15803D}
.btn-copy svg{width:18px;height:18px}
.prompt{margin:0;padding:22px 24px;white-space:pre-wrap;overflow-wrap:anywhere;word-break:keep-all;tab-size:2;font-family:'Paperlogy','Pretendard',sans-serif;font-size:16.5px;line-height:1.86;color:#1E293B;background:#fff}
.prompt::selection{background:#DBEAFE}
.aigrp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:9px;padding:14px 18px 18px;border-top:1px solid var(--line2);background:#fff}
.aipill{display:inline-flex;align-items:center;justify-content:center;gap:7px;min-height:50px;padding:10px 8px;border:1px solid var(--line);border-radius:999px;background:#fff;color:var(--ink2);font-size:15.5px;font-weight:700;letter-spacing:-.02em;white-space:nowrap;transition:background .15s,border-color .15s,color .15s,transform .15s}
.aipill:hover{background:var(--blue-soft);border-color:var(--blue-line);color:var(--blue-deep)}
.aipill:active{transform:translateY(1px)}
.aipill .dot{width:6px;height:6px;border-radius:50%;background:var(--blue);flex:0 0 auto}
.aipill .ar2{font-size:13px;color:#94A3B8}
.aihint{margin:0;padding:0 18px 16px;font-size:13px;line-height:1.6;color:#94A3B8;background:#fff;word-break:keep-all}

/* 페이지 이동 */
.pager{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:30px;padding-top:20px;border-top:1px solid var(--line)}
.pgbtn{display:inline-flex;align-items:center;gap:8px;max-width:48%;min-height:52px;padding:10px 18px;border:1px solid var(--line);border-radius:14px;background:#fff;font-size:15.5px;font-weight:700;color:var(--ink2);transition:background .15s,color .15s;min-width:0}
.pgbtn:hover{background:var(--paper);color:var(--ink)}
.pgbtn span{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.pgbtn:disabled{opacity:.35;cursor:default}
.pgbtn .ar{color:var(--blue);flex:0 0 auto}

/* 00 가이드 */
.sgrid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:26px}
.scard{display:grid;grid-template-columns:104px minmax(0,1fr);gap:14px;align-items:center;padding:14px;border:1px solid var(--line);border-radius:18px;background:#fff;transition:border-color .15s,box-shadow .15s,transform .15s}
.scard:hover{border-color:var(--blue-line);box-shadow:0 10px 24px -18px rgba(15,23,42,.5);transform:translateY(-1px)}
.scard .sw{min-width:0}
.scard .sw svg{display:block;width:100%;height:auto;border-radius:10px}
.scard b{display:block;font-size:15px;font-weight:800;letter-spacing:-.02em;color:var(--ink)}
.scard .ko{display:block;margin-top:2px;font-size:13.5px;color:var(--muted);line-height:1.5}
.scard code{display:inline-block;margin-top:8px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12.5px;color:var(--blue-deep);background:var(--blue-soft);border:1px solid #DBEAFE;border-radius:7px;padding:2px 7px;white-space:nowrap;max-width:100%;overflow:hidden;text-overflow:ellipsis}
.howto{margin-top:24px;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.step{padding:16px 18px;border:1px solid var(--line);border-radius:16px;background:var(--paper)}
.step .sh{display:flex;align-items:center;gap:8px;font-size:14.5px;font-weight:800;color:var(--ink)}
.step .sh i{display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--blue);color:#fff;font-size:12.5px;font-style:normal;font-weight:800;flex:0 0 auto}
.step p{margin-top:7px;font-size:14px;line-height:1.6;color:var(--ink2);word-break:keep-all}
.codebox{margin-top:16px;display:flex;flex-wrap:wrap;align-items:center;gap:10px;padding:14px 16px;border:1px solid var(--line);border-radius:14px;background:var(--paper)}
.codebox code{font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:15px;color:var(--ink);word-break:break-all}
.codebox .hintword{font-size:13px;color:var(--muted)}
.pick-table{margin-top:24px;border:1px solid var(--line);border-radius:18px;overflow:hidden}
.pick-row{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.3fr);gap:14px;padding:14px 18px;border-top:1px solid var(--line2);font-size:14.5px;line-height:1.6}
.pick-row:first-child{border-top:0;background:var(--paper);font-size:13px;font-weight:700;letter-spacing:.03em;color:var(--muted)}
.pick-row b{color:var(--ink);font-weight:700}
.pick-row span{color:var(--ink2);word-break:keep-all}
.note-sm{margin-top:22px;padding:16px 18px;border-left:4px solid var(--blue);border-radius:0 14px 14px 0;background:var(--blue-soft);font-size:15px;line-height:1.7;color:var(--ink2);word-break:keep-all}
.note-sm b{color:var(--blue-deep)}

/* 모바일 하단 바 */
.mbar{display:none}

@media (max-width:1180px){
  :root{--sidebar:266px}
  main{padding:38px 34px 64px}
  .nav-item{font-size:15px;padding:9px 11px;gap:10px}
  .brand b{font-size:18px}
  .scard{grid-template-columns:92px minmax(0,1fr)}
}
@media (max-width:980px){
  .cards{grid-template-columns:1fr}
  .card.preview{order:2}
  .sgrid{grid-template-columns:1fr}
  .howto{grid-template-columns:1fr}
}
@media (max-width:900px){
  .topbar{display:flex;position:fixed;inset:0 0 auto 0;z-index:70;align-items:center;gap:10px;height:58px;padding:0 12px;background:rgba(255,255,255,.94);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
  .topbar .menu{display:grid;place-items:center;width:42px;height:42px;border:1px solid var(--line);border-radius:12px;background:#fff;flex:0 0 auto}
  .topbar .menu svg{width:20px;height:20px}
  .topbar .tt{min-width:0;font-size:14.5px;font-weight:800;letter-spacing:-.02em;line-height:1.25;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .topbar .tt span{display:block;font-size:11.5px;font-weight:600;color:var(--muted);letter-spacing:0}
  .sidebar{position:fixed;inset:0 auto 0 0;z-index:80;width:290px;max-width:84vw;transform:translateX(-102%);transition:transform .24s ease;box-shadow:0 0 40px rgba(15,23,42,.18)}
  .sidebar.open{transform:none}
  .scrim{display:block;position:fixed;inset:0;z-index:75;background:rgba(15,23,42,.4);opacity:0;pointer-events:none;transition:opacity .24s}
  .scrim.on{opacity:1;pointer-events:auto}
  .app{grid-template-columns:minmax(0,1fr)}
  main{padding:76px 18px calc(96px + env(safe-area-inset-bottom))}
  .p-head{gap:12px 14px}
  .pnum{font-size:44px}
  h1{font-size:clamp(25px,6.6vw,32px);letter-spacing:-.035em}
  .guide{font-size:16px}
  .pblk{border-radius:16px}
  .pbar{padding:12px 14px}
  .pbar .plabel{font-size:13.5px}
  .btn-copy{min-height:44px;padding:9px 15px;font-size:15px}
  .prompt{padding:18px 16px;font-size:15.5px;line-height:1.82}
  .aigrp{padding:12px 14px 14px;gap:7px}
  .aipill{min-height:46px;font-size:14px;padding:8px 4px;gap:5px}
  .aipill .ar2{display:none}
  .aihint{padding:0 14px 14px}
  .pager{display:none}
  .mbar{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;position:fixed;inset:auto 0 0 0;z-index:65;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:rgba(255,255,255,.96);backdrop-filter:blur(12px);border-top:1px solid var(--line)}
  .mbar button{display:grid;place-items:center;width:46px;height:46px;border:1px solid var(--line);border-radius:13px;background:#fff;color:var(--blue-deep)}
  .mbar button:disabled{opacity:.3}
  .mbar .cnt{text-align:center;font-size:13.5px;font-weight:700;color:var(--ink2);font-variant-numeric:tabular-nums}
  .mbar .cnt span{display:block;font-size:11.5px;font-weight:600;color:#94A3B8;max-width:100%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
  .card{padding:16px 16px;border-radius:16px}
  .concept li{font-size:15.5px}
  .scard{grid-template-columns:84px minmax(0,1fr);gap:12px;padding:12px}
  .pick-row{grid-template-columns:1fr;gap:4px;padding:12px 16px}
  .pick-row:first-child{display:none}
  .pick-row b{font-size:14px}
  .toast{left:12px;right:12px;bottom:calc(78px + env(safe-area-inset-bottom));text-align:center}
}
@media (max-width:420px){
  .pnum{font-size:38px}
  main{padding-left:14px;padding-right:14px}
  .aipill{font-size:13px}
  .btn-copy{font-size:14.5px;padding:8px 13px}
  .pbar{gap:8px}
}

/* 토스트 */
.toast{position:fixed;left:50%;bottom:26px;transform:translate(-50%,14px);z-index:90;padding:13px 20px;border-radius:14px;background:#0F172A;color:#fff;font-size:15px;font-weight:600;box-shadow:0 18px 40px -18px rgba(15,23,42,.7);opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;max-width:calc(100% - 32px)}
.toast.on{opacity:1;transform:translate(-50%,0)}
@media print{
  .sidebar,.topbar,.mbar,.scrim,.pager,.btn-copy,.aigrp,.aihint{display:none!important}
  main{padding:0}
  .page{display:block!important;page-break-after:always}
}
"""

JS = r"""
(function(){
  "use strict";
  var TOTAL = 9;
  var current = 0;
  var pages = [].slice.call(document.querySelectorAll(".page"));
  var navItems = [].slice.call(document.querySelectorAll(".nav-item"));
  var sidebar = document.getElementById("sidebar");
  var scrim = document.getElementById("scrim");
  var menuBtn = document.getElementById("menuBtn");
  var progNum = document.getElementById("progNum");
  var bar = document.getElementById("bar");
  var mPrev = document.getElementById("mPrev");
  var mNext = document.getElementById("mNext");
  var mCnt = document.getElementById("mCnt");
  var mName = document.getElementById("mName");
  var toast = document.getElementById("toast");
  var toastTimer = null;

  function showToast(msg){
    toast.textContent = msg;
    toast.classList.add("on");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function(){ toast.classList.remove("on"); }, 2400);
  }
  function lastPager(n, btn, labelId){
    if (!btn) return;
    if (n <= 0 || n >= TOTAL){ btn.disabled = true; return; }
    btn.disabled = false;
    var t = pages[n].getAttribute("data-nav");
    var s = btn.querySelector(".lbl");
    if (s) s.textContent = t;
  }
  function showPage(n, focus){
    n = Math.max(0, Math.min(TOTAL - 1, n));
    current = n;
    pages.forEach(function(p, i){ p.classList.toggle("on", i === n); });
    navItems.forEach(function(a){ a.classList.toggle("on", Number(a.getAttribute("data-page")) === n); });
    if (progNum) progNum.textContent = String(n + 1);
    if (bar) bar.style.width = ((n + 1) / TOTAL * 100) + "%";
    if (mCnt) mCnt.textContent = String(n + 1) + " / " + TOTAL;
    if (mName) mName.textContent = pages[n].getAttribute("data-nav");
    if (mPrev) mPrev.disabled = n === 0;
    if (mNext) mNext.disabled = n === TOTAL - 1;
    lastPager(n - 1, document.getElementById("pPrev"));
    lastPager(n + 1, document.getElementById("pNext"));
    try { history.replaceState(null, "", "#p" + n); } catch(e){}
    closeDrawer();
    window.scrollTo({ top: 0, behavior: "auto" });
    if (focus){
      var h = pages[n].querySelector("h1");
      if (h) h.focus({ preventScroll: true });
    }
  }
  function openDrawer(){ sidebar.classList.add("open"); scrim.classList.add("on"); if (menuBtn) menuBtn.setAttribute("aria-expanded", "true"); }
  function closeDrawer(){ sidebar.classList.remove("open"); scrim.classList.remove("on"); if (menuBtn) menuBtn.setAttribute("aria-expanded", "false"); }

  navItems.forEach(function(a){
    a.addEventListener("click", function(e){
      e.preventDefault();
      showPage(Number(a.getAttribute("data-page")), true);
    });
  });
  [].slice.call(document.querySelectorAll("[data-goto]")).forEach(function(a){
    a.addEventListener("click", function(e){
      e.preventDefault();
      showPage(Number(a.getAttribute("data-goto")), true);
    });
  });
  var pPrev = document.getElementById("pPrev");
  var pNext = document.getElementById("pNext");
  if (pPrev) pPrev.addEventListener("click", function(){ showPage(current - 1, false); });
  if (pNext) pNext.addEventListener("click", function(){ showPage(current + 1, false); });
  if (mPrev) mPrev.addEventListener("click", function(){ showPage(current - 1, false); });
  if (mNext) mNext.addEventListener("click", function(){ showPage(current + 1, false); });
  if (menuBtn) menuBtn.addEventListener("click", function(){ sidebar.classList.contains("open") ? closeDrawer() : openDrawer(); });
  if (scrim) scrim.addEventListener("click", closeDrawer);
  document.addEventListener("keydown", function(e){
    if (e.key === "Escape") closeDrawer();
  });
  window.addEventListener("resize", function(){ if (window.innerWidth >= 901) closeDrawer(); });

  /* 안드로이드: 제미나이 앱으로 바로 열기 */
  var GEM_INTENT = "intent://gemini.google.com/app#Intent;scheme=https;package=com.google.android.apps.bard;S.browser_fallback_url=https%3A%2F%2Fgemini.google.com%2Fapp;end";
  var isAndroid = /Android/i.test(navigator.userAgent);
  if (isAndroid){
    [].slice.call(document.querySelectorAll('a[data-ai="gemini"]')).forEach(function(a){
      a.setAttribute("href", GEM_INTENT);
      a.removeAttribute("target");
      a.setAttribute("rel", "noopener");
    });
  }

  /* 복사 */
  function legacyCopy(text){
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.top = "0";
    ta.style.left = "0";
    ta.style.width = "1px";
    ta.style.height = "1px";
    ta.style.padding = "0";
    ta.style.border = "0";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    var ok = false;
    try { ta.focus(); ta.select(); ta.setSelectionRange(0, text.length); ok = document.execCommand("copy"); } catch(e){ ok = false; }
    document.body.removeChild(ta);
    return ok;
  }
  function selectNode(node){
    try {
      var r = document.createRange();
      r.selectNodeContents(node);
      var s = window.getSelection();
      s.removeAllRanges();
      s.addRange(r);
      return true;
    } catch(e){ return false; }
  }
  [].slice.call(document.querySelectorAll("[data-copy]")).forEach(function(btn){
    btn.addEventListener("click", function(){
      var pre = document.getElementById(btn.getAttribute("data-copy"));
      if (!pre) return;
      var text = pre.innerText.replace(/\u00a0/g, " ");
      var label = btn.innerHTML;
      var done = function(){
        btn.classList.add("done");
        btn.innerHTML = '✅ 복사했어요';
        showToast("복사했어요. 제미나이·챗GPT·클로드 중 하나를 눌러 붙여넣으세요.");
        setTimeout(function(){ btn.classList.remove("done"); btn.innerHTML = label; }, 2200);
      };
      if (navigator.clipboard && window.isSecureContext){
        navigator.clipboard.writeText(text).then(done).catch(function(){
          if (legacyCopy(text)) done();
          else if (selectNode(pre)) showToast("프롬프트가 선택됐어요. 길게 눌러 '복사'를 눌러 주세요.");
          else showToast("프롬프트를 길게 눌러 복사해 주세요.");
        });
      } else if (legacyCopy(text)){
        done();
      } else if (selectNode(pre)){
        showToast("프롬프트가 선택됐어요. 길게 눌러 '복사'를 눌러 주세요.");
      } else {
        showToast("프롬프트를 길게 눌러 복사해 주세요.");
      }
    });
  });

  /* 시작: 해시가 있으면 그 쪽, 없으면 00 */
  var m = /^#p(\d)$/.exec(location.hash || "");
  showPage(m ? Number(m[1]) : 0, false);
  window.addEventListener("hashchange", function(){
    var mm = /^#p(\d)$/.exec(location.hash || "");
    if (mm) showPage(Number(mm[1]), false);
  });
})();
"""


# ─────────────────────────── HTML 조립 ───────────────────────────
def style_badge(key):
    name, desc = STYLE_INFO[key]
    return (f'<div class="style-row"><span class="style-chip"><span class="dot"></span>'
            f'/mindmap {key}</span><span class="style-desc">{html.escape(name)} · {html.escape(desc)}</span></div>')


def headline(t):
    """제목의 괄호 부분이 줄 중간에서 쪼개지지 않게 감싼다."""
    esc = html.escape(t)
    return re.sub(r"(\()([^()]+)(\))", r'<span class="nw">\1\2\3</span>', esc)


def page_guide(p):
    styles = "".join(
        f'''<a class="scard" href="#p{i+1}" data-goto="{i+1}">
      <div class="sw">{SWATCH[k]()}</div>
      <div>
        <b>{html.escape(k)}</b>
        <span class="ko">{html.escape(n)}</span>
        <code>/mindmap {k}</code>
      </div>
    </a>''' for i, (k, n, d) in enumerate(STYLES))
    return f'''
  <div class="sgrid">{styles}</div>

  <div class="howto">
    <div class="step"><b class="sh"><i>1</i>수업 고르기</b><p>아래 목차에서 오늘 수업을 고릅니다. 스타일 카드를 눌러도 바로 그 페이지로 갑니다.</p></div>
    <div class="step"><b class="sh"><i>2</i>프롬프트 복사</b><p>각 페이지의 <b>[프롬프트 복사]</b>를 누릅니다. 초1 눈높이 조건까지 다 들어 있어요.</p></div>
    <div class="step"><b class="sh"><i>3</i>AI에 붙여넣기</b><p>제미나이·챗GPT·클로드 중 하나를 열고 붙여넣은 뒤 그대로 보냅니다.</p></div>
  </div>

  <div class="codebox">
    <code>/mindmap [스타일] [주제]</code>
    <span class="hintword">예: /mindmap watercolor 자음과 모음</span>
  </div>

  <div class="pick-table">
    <div class="pick-row"><b>이럴 때</b><span>이 스타일</span></div>
    <div class="pick-row"><b>교실 벽에 붙일 때</b><span>blackboard · organic — 선이 굵고 멀리서도 잘 보여요</span></div>
    <div class="pick-row"><b>아이가 따라 그릴 때</b><span>pencil · sketchnote — 선이 단순해 따라 그리기 쉬워요</span></div>
    <div class="pick-row"><b>부모님께 보여 드릴 때</b><span>watercolor · handwritten — 따뜻하고 편안한 느낌</span></div>
    <div class="pick-row"><b>개념을 정리할 때</b><span>visualthinking · highlighter — 중요한 곳이 한눈에 들어와요</span></div>
  </div>

  <p class="note-sm"><b>그림이 마음에 안 들면</b> 한마디만 더 붙여 보세요. "같은 조건으로 다시, 글씨를 더 크게" 또는 "색을 2가지로 줄여서" — 스타일은 그대로 두고 다시 그리게 하면 됩니다.</p>'''


def page_topic(p, idx):
    key = p["style"]
    info = STYLE_INFO[key]
    bullets = "".join(f"<li>{html.escape(x)}</li>" for x in p["concept"])
    svg = PREVIEW[key](p["no"], p["center"], p["labels"])
    pre = html.escape(p["prompt"])
    return f'''
  <header class="p-head">
    <div class="pnum">{p["no"]}</div>
    <div class="p-body">
      <p class="kicker">{html.escape(p["kicker"])}</p>
      <h1 tabindex="-1">{headline(p["title"])}</h1>
      <p class="guide">{html.escape(p["guide"])}</p>
      {style_badge(key)}
    </div>
  </header>

  <div class="cards">
    <section class="card concept">
      <h2>오늘 배울 핵심 개념</h2>
      <ul>{bullets}</ul>
      <p class="tip"><b>수업 팁</b>{html.escape(p["tip"])}</p>
    </section>
    <section class="card preview">
      {svg}
      <p class="pcap">이 스타일로 나오는 그림 예시 · 실제 결과는 조금씩 달라요</p>
    </section>
  </div>

  <section class="pblk">
    <div class="pbar">
      <span class="plabel"><i></i>복사할 프롬프트</span>
      <button class="btn-copy" type="button" data-copy="pre-{p["no"]}">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="9" y="9" width="12" height="12" rx="2"/><path d="M5 15V5a2 2 0 012-2h10"/></svg>
        프롬프트 복사
      </button>
    </div>
    <pre class="prompt" id="pre-{p["no"]}">{pre}</pre>
    <div class="aigrp">
      <a class="aipill" data-ai="gemini" href="https://gemini.google.com/app" target="_blank" rel="noopener"><span class="dot"></span>제미나이</a>
      <a class="aipill" href="https://chatgpt.com/" target="_blank" rel="noopener"><span class="dot"></span>ChatGPT</a>
      <a class="aipill" href="https://claude.ai/new" target="_blank" rel="noopener"><span class="dot"></span>클로드</a>
    </div>
    <p class="aihint">복사한 뒤 AI를 열고 붙여넣으세요. 안드로이드 폰에서는 제미나이 앱이 바로 열립니다.</p>
  </section>
'''


def build():
    # nav
    groups = []
    for p in PAGES:
        if p.get("kind") == "guide":
            groups.append(("가이드", [p]))
        else:
            if not groups or groups[-1][0] != p["group"]:
                groups.append((p["group"], [p]))
            else:
                groups[-1][1].append(p)
    nav = []
    for gname, items in groups:
        nav.append(f'<div class="nav-sep">{html.escape(gname)}</div>')
        for p in items:
            nav.append(f'<a class="nav-item" href="#p{PAGES.index(p)}" data-page="{PAGES.index(p)}">'
                       f'<span class="n">{p["no"]}</span><span>{html.escape(p["nav"])}</span></a>')
    nav_html = "\n".join(nav)

    pages_html = []
    for i, p in enumerate(PAGES):
        attr = f' data-nav="{html.escape(p["nav"])}"'
        if p.get("kind") == "guide":
            body = f'''
  <header class="p-head">
    <div class="pnum">{p["no"]}</div>
    <div class="p-body">
      <p class="kicker">{html.escape(p["kicker"])}</p>
      <h1 tabindex="-1">{headline(p["title"])}</h1>
      <p class="guide">{html.escape(p["guide"])}</p>
    </div>
  </header>
{page_guide(p)}'''
        else:
            body = page_topic(p, i)
        pages_html.append(f'<article class="page{" on" if i == 0 else ""}" id="p{i}"{attr}>{body}</article>')

    doc = f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="color-scheme" content="light">
<title>초1 국어·수학·바즐슬 마인드맵 프롬프트북 | 더콘텐츠스쿨</title>
<meta name="description" content="초등 1학년 국어·수학·바른생활·슬기로운생활·즐거운생활을 /mindmap 8가지 스타일로 그리는 교사용 프롬프트북. 프롬프트 복사 후 제미나이·챗GPT·클로드에 붙여넣기.">
<style>{CSS}</style>
</head>
<body>
<div class="topbar">
  <button class="menu" id="menuBtn" type="button" aria-label="목차 열기" aria-expanded="false" aria-controls="sidebar">
    <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>
  </button>
  <div class="tt">초1 마인드맵 프롬프트북<span>8가지 스타일로 그리는 우리 반 수업</span></div>
</div>
<div class="scrim" id="scrim"></div>
<div class="app">
  <aside class="sidebar" id="sidebar" aria-label="목차">
    <div class="brand">
      <b>초1 마인드맵<br>프롬프트북</b>
      <span>더콘텐츠스쿨 · 오현주</span>
    </div>
    <nav class="toc">
{nav_html}
    </nav>
    <div class="side-foot">
      <div class="prog"><span>보는 중</span><b id="progNum">1</b></div>
      <div class="bar"><i id="bar"></i></div>
      <p class="side-note">프롬프트는 그대로 복사해 쓰고, 마음에 안 드는 부분만 한 줄 고쳐 쓰세요.</p>
    </div>
  </aside>

  <main id="main">
{"".join(pages_html)}
    <div class="pager">
      <button class="pgbtn" id="pPrev" type="button"><span class="ar">←</span> <span class="lbl">이전</span></button>
      <button class="pgbtn" id="pNext" type="button"><span class="lbl">다음</span> <span class="ar">→</span></button>
    </div>
  </main>
</div>

<div class="mbar" id="mbar">
  <button type="button" id="mPrev" aria-label="이전 페이지"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
  <div class="cnt"><span id="mName">스타일 가이드</span><b id="mCnt">1 / 9</b></div>
  <button type="button" id="mNext" aria-label="다음 페이지"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script>{JS}</script>
</body>
</html>'''
    OUT.write_text(doc, encoding="utf-8")
    print("wrote", OUT, len(doc), "bytes")


if __name__ == "__main__":
    build()
