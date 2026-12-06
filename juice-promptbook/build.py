#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""주스 프롬프트북 웹교안 빌더 (더콘텐츠스쿨 | 오현주 강사)"""
import io, json, os, pathlib

BASE = pathlib.Path(__file__).resolve().parent
SRC = BASE.parent.parent / "work" / "juice"

TITLES = ["우리 매장 대표사진", "고퀄 메뉴사진", "아이폰 6 감성 사진", "우리 매장을 랜드마크로", "V컷",
          "글자강조 심플이미지형", "실사 메뉴 강조", "대표 상품을 잡지 표지로", "포스트모던 미술 작품"]

SVGS = [
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="15" y="24" width="90" height="69" rx="10" fill="#dbe6ef"></rect><path d="M37 24l7-10h32l7 10"></path><circle cx="60" cy="58" r="23" fill="#f8fafc"></circle><circle cx="60" cy="58" r="14" fill="#e4bfa2"></circle><circle cx="60" cy="58" r="6" fill="#b44929" stroke="none"></circle><path d="M92 37h2" stroke="#b44929" stroke-width="4"></path><path d="m17 104 9 2m68 0 9-2"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="60" cy="91" rx="42" ry="7" fill="#233b5010" stroke="none"></ellipse><path d="M22 56h73c-2 21-16 32-36 32S25 77 22 56Z" fill="#dbe6ef"></path><path d="M29 51c5-10 13-13 20-10 5-13 19-14 25-2 12-2 17 3 20 12" fill="#f2d6bc"></path><path d="m41 49 8-7m14 7 7-10" stroke="#b44929"></path><path d="M15 31v50m-5-50v18h10V31m88 0v50m0-50c-8 6-9 17 0 22"></path><path d="m87 19 2-6 2 6 6 2-6 2-2 6-2-6-6-2Z" fill="#b44929" stroke="none"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="35" y="11" width="51" height="95" rx="10" fill="#dbe6ef"></rect><rect x="41" y="25" width="39" height="62" rx="2" fill="#f6f8fb"></rect><path d="M51 19h20"></path><circle cx="60.5" cy="96" r="4"></circle><circle cx="60" cy="51" r="12" fill="#e4bfa2" stroke="none"></circle><path d="m41 76 12-13 9 7 9-10 9 12" stroke="#b44929"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M20 52h79v48H20Z" fill="#dbe6ef"></path><path d="m16 52 9-26h69l10 26Z" fill="#f3d8c2"></path><path d="m36 27-4 25m21-25-1 25m20-25 2 25m13-25 5 25" stroke="#b44929"></path><rect x="32" y="66" width="20" height="34" rx="2" fill="#f7f9fc"></rect><rect x="64" y="66" width="23" height="19" rx="2" fill="#f7f9fc"></rect><path d="M57 19V8h25l-5 6 5 5Z" fill="#b44929" stroke="none"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="17" y="19" width="86" height="83" rx="9" fill="#dbe6ef"></rect><path d="m30 37 30 44 30-44" stroke="#b44929" stroke-width="5"></path><path d="M31 91h58"></path><path d="m16 13-5-5m93 5 5-5"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="15" y="25" width="90" height="73" rx="8" fill="#dbe6ef"></rect><path d="M36 75 51 43h4l15 32M42 64h22" stroke="#b44929" stroke-width="4"></path><path d="M75 57c13-5 17 1 17 8v11m0-7c-18-4-21 10-7 7l7-4"></path><path d="M32 87h55"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><path d="M18 19h18M18 19v18m84-18H84m18 0v18M18 101h18m-18 0V83m84 18H84m18 0V83" stroke="#b44929"></path><path d="M40 41h39l-4 52H44Z" fill="#e5c6aa"></path><path d="M45 32h29v9H45Z" fill="#dbe6ef"></path><path d="M58 33V17l16-6"></path><path d="M46 56h27m-25 9h23" stroke="#f7f9fc" stroke-width="4"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="25" y="13" width="70" height="94" rx="3" fill="#dbe6ef"></rect><path d="M36 29h48" stroke="#b44929" stroke-width="5"></path><path d="M36 39h30m-30 9h18m21-9h9m-9 9h9"></path><path d="M51 62h19l3 31H48Z" fill="#e4bfa2"></path><path d="M55 55h11v7H55Z" fill="#f7f9fc"></path><path d="M35 96h7m38 0h5" stroke="#b44929"></path></svg>""",
"""<svg viewBox="0 0 120 120" fill="none" stroke="#375368" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><rect x="16" y="17" width="88" height="87" rx="3" fill="#dbe6ef"></rect><path d="M25 26h70v69H25Z" fill="#f7f0e7" stroke="none"></path><circle cx="69" cy="48" r="17" fill="#b44929" stroke="none"></circle><path d="m25 95 28-40 18 40Z" fill="#385b73" stroke="none"></path><path d="m70 77 25-14v32H70Z" fill="#e4bfa2" stroke="none"></path><path d="m39 26-6 23m57 32-7 14"></path></svg>""",
]

GUIDE = ("<p>준비하신 주스병 사진을 먼저 chatgpt에 첨부해주세요</p>"
         "<p>프롬프트를 복사해서 chatgpt에 붙여넣어주세요</p>")

COPY_ICON = ('<svg viewBox="0 0 28 28" fill="none" stroke="currentColor" aria-hidden="true">'
             '<rect x="9" y="8" width="15" height="17" rx="3"></rect>'
             '<path d="M18 3H7a3 3 0 0 0-3 3v12"></path></svg>')

COMPOSER = ("""<div class="composer-footer"><span class="composer-plus" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M12 5v14M5 12h14"></path></svg></span><svg class="composer-mock" viewBox="0 0 306 44" fill="none" aria-hidden="true" focusable="false"><text x="3" y="27" fill="#26313d" font-family="Pretendard,sans-serif" font-size="16">GPT-6.1 Sol Light</text><path d="m172 20 4 4 4-4" stroke="#6b7783" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round"></path><g stroke="#2b333b" stroke-width="1.5" stroke-linecap="round"><rect x="214" y="12" width="8" height="14" rx="4"></rect><path d="M211 21v1a7 7 0 0 0 14 0v-1m-7 8v4m-4 0h8"></path></g><circle cx="284" cy="22" r="20" fill="#11171d"></circle><path d="M284 31V13m-7 7 7-7 7 7" stroke="white" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"></path></svg></div>""")

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))

CSS = r"""
:root{--ink:#1c3042;--muted:#53677b;--accent:#b44929;--line:#cbd5e2;--sidebar:300px;--r-control:16px;--r-panel:24px;--reading-width:880px}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;color:var(--ink);background:#f4f7fb;font-family:Pretendard,'Pretendard Variable','Apple SD Gothic Neo','Malgun Gothic',sans-serif;font-synthesis:none}
button,input{font:inherit}
button{color:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}
button:focus-visible,.prompt-text:focus-visible,input:focus-visible{outline:3px solid var(--accent);outline-offset:4px}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
[hidden]{display:none!important}

/* ───────── 로그인 화면 ───────── */
.cover{--cream:#fff3d9;--hair:rgba(210,224,255,.34);position:relative;isolation:isolate;display:flex;flex-direction:column;min-height:100svh;overflow-x:clip;padding:0 clamp(22px,5.1vw,104px);color:var(--cream);background:radial-gradient(ellipse at 52% 55%,#204fa5 0%,#123a88 27%,#0a2867 55%,#061c4c 90%)}
.cover:before{content:"";position:absolute;inset:0;z-index:-1;pointer-events:none;background:linear-gradient(112deg,rgba(65,120,231,.14),transparent 36%,transparent 74%,rgba(2,9,31,.24))}
.mast{min-height:clamp(70px,12svh,124px);display:flex;align-items:center;justify-content:space-between;gap:20px;border-bottom:1px solid var(--hair)}
.mast .mark{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.mast .mark b{font-size:clamp(15px,1.15vw,19px);font-weight:800;letter-spacing:.24em;color:#eef4ff}
.mast .mark span{font-size:clamp(12px,1vw,14px);letter-spacing:.18em;color:#9fb8e6;white-space:nowrap}
.entry{width:100%;max-width:1560px;margin:auto;flex:1;display:grid;align-items:center;grid-template-columns:minmax(0,1.06fr) minmax(0,.94fr);gap:clamp(20px,3.4vw,60px);padding:clamp(20px,4.6svh,56px) 0}
.intro{position:relative;z-index:2;min-width:0}
.kicker{margin:0 0 22px;font-size:clamp(12px,1.05vw,15px);letter-spacing:.3em;color:#a8c1ee;text-transform:uppercase}
.intro h1{margin:0;font:600 clamp(42px,5.2vw,88px)/1.06 Pretendard,'Pretendard Variable','Baskerville','Times New Roman',serif;letter-spacing:-.05em;color:#fff6e2}
.intro h1 em{display:inline-block;font-style:italic;font-size:.93em;letter-spacing:-.05em;color:#ffe6b8}
.intro .lead{margin:26px 0 0;font-size:clamp(14px,1.08vw,18px);line-height:1.85;color:#d5e2fb;letter-spacing:-.02em;max-width:34em}
.form{margin-top:clamp(24px,4svh,40px);display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.62fr) auto;gap:10px;align-items:end;max-width:620px}
.field{display:flex;flex-direction:column;gap:8px;min-width:0}
.field label{font-size:12px;letter-spacing:.16em;color:#a8c1ee;text-transform:uppercase}
.field input{height:56px;border-radius:14px;border:1px solid rgba(190,212,255,.32);background:rgba(230,239,255,.08);color:#fff;font-size:17px;padding:0 16px;letter-spacing:.02em;backdrop-filter:blur(10px)}
.field input::placeholder{color:#9db4dd}
.field input:focus{border-color:#ffd98a;background:rgba(230,239,255,.14);outline:none}
.go{height:56px;border-radius:14px;border:1px solid #ffdf9e;background:linear-gradient(150deg,#ffe3ab,#f4c46a);color:#12244a;font-weight:800;font-size:17px;padding:0 26px;letter-spacing:-.01em;box-shadow:0 10px 26px #04143a55,inset 0 1px 0 #fff8;transition:transform .15s,box-shadow .15s;white-space:nowrap}
.go:hover{transform:translateY(-2px);box-shadow:0 14px 30px #04143a66,inset 0 1px 0 #fff8}
.go:active{transform:translateY(1px)}
.hint{margin:16px 0 0;font-size:13px;line-height:1.7;color:#9db4dd}
.err{margin:14px 0 0;font-size:14px;color:#ffcf9b;min-height:1.2em}
.product{position:relative;display:grid;place-items:center;min-width:0}
.studio{position:relative;isolation:isolate;width:100%;display:grid;place-items:center}
.bloom{position:absolute;inset:6% 4%;background:radial-gradient(ellipse at center,#8fbeff6b 0%,#579aff3d 30%,#579aff00 68%);filter:blur(6px);z-index:-1}
.shot{margin:0;width:min(100%,430px);aspect-ratio:3/4;border-radius:32px;overflow:hidden;border:1px solid rgba(224,236,255,.34);box-shadow:0 30px 70px #02102f6b,0 2px 0 #ffffff2e inset;transform:rotate(2.2deg);background:#12325f}
.shot img{display:block;width:100%;height:100%;object-fit:cover;object-position:52% 45%}
.shot img.wide{display:none}
.cap{margin:22px 0 0;text-align:center;font-size:13px;letter-spacing:.18em;color:#9fb8e6;text-transform:uppercase}
.orbit{position:absolute;left:50%;top:50%;width:118%;height:120%;margin-left:-59%;border:1px solid #b6d9ff45;border-radius:50%;transform:translateY(-50%) rotate(-24deg);pointer-events:none}
.foot{border-top:1px solid var(--hair);padding:20px 0 26px;display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:12px;letter-spacing:.1em;color:#8fa9d6}

/* ───────── 수업 화면 ───────── */
.tools{height:44px;display:flex;align-items:center;justify-content:flex-end;padding:0 20px;background:#f4f7fb}
.tools button{border:0;background:transparent;color:#4c6176;font-size:15px;padding:6px 10px;border-radius:9px}
.tools button:hover{background:#ffffffb0;color:var(--ink)}
.app{height:calc(100dvh - 44px);display:grid;grid-template-columns:var(--sidebar) minmax(0,1fr);max-width:2400px;margin:auto;overflow:hidden}
.topic-radio{position:absolute;width:1px;height:1px;opacity:0;pointer-events:none}
aside{background:#e9eef5;border-right:1px solid #dce4ed;min-height:0;display:flex;flex-direction:column}
.brand{font-size:22px;font-weight:700;letter-spacing:-.7px;line-height:1.4;padding:43px 24px 39px;white-space:nowrap}
nav{padding:3px 16px 30px;overflow:auto;scrollbar-width:thin;scrollbar-color:#b9c6d6 transparent;min-height:0}
.nav-item{position:relative;isolation:isolate;overflow:hidden;cursor:pointer;display:flex;align-items:flex-start;gap:14px;width:100%;padding:14px 15px;min-height:58px;border-radius:12px;font-size:19px;line-height:1.45;word-break:keep-all;margin:7px 0;border:1px solid transparent;background:transparent;backdrop-filter:none;color:#4c6176;transition:background .16s,color .16s}
.nav-item:before{content:"";display:none;position:absolute;inset:0;border-radius:inherit;background:linear-gradient(135deg,#ffffff0d,transparent 55%);z-index:-1;pointer-events:none}
.nav-item:hover{background:#ffffff70;color:#1c3042}
.nav-item .n{font-variant-numeric:tabular-nums;color:#74869a;min-width:22px;flex-shrink:0}
nav hr{border:0;border-top:1px solid #c5d1df;margin:16px 15px}
main{background:#f6f8fb;padding:32px 54px;min-height:0;display:block;min-width:0}
.prompt-page{display:none;flex-direction:column;height:100%;min-height:0;gap:16px}
.prompt-page header{display:grid;grid-template-columns:minmax(0,1fr) auto;grid-template-areas:'heading heading' '. action';gap:16px 24px;min-height:0;height:auto;padding:0;flex-shrink:0}
.heading-group{grid-area:heading;width:100%;max-width:none}
.heading{display:flex;gap:22px;align-items:center;max-width:1100px;min-height:80px;padding:0;min-width:0}
.number{font-size:70px;letter-spacing:-4px;line-height:1;font-weight:800;color:var(--accent);flex:none;min-width:76px}
h1{font-size:58px;line-height:1.18;letter-spacing:-2px;font-weight:800;margin:0;word-break:keep-all;text-wrap:balance}
.guide{margin:8px 0 0 98px;padding:0;font-size:21px;line-height:1.6;font-weight:450;color:#53677b}
.guide p{margin:0;word-break:keep-all}
.actions{grid-area:action;position:static;display:flex;align-items:center;justify-content:flex-end;flex-direction:row;gap:20px;padding:0;width:auto;height:72px;justify-self:end}
.topic-art{display:flex;width:80px;height:72px;margin:0;align-items:center;justify-content:center}
.topic-art svg{width:100%;height:100%;overflow:visible;filter:none}
.copy{min-width:252px;min-height:72px;display:flex;align-items:center;justify-content:center;gap:15px;padding:16px 24px;position:relative;isolation:isolate;overflow:hidden;border-radius:var(--r-control);border:1px solid #536d82;background:linear-gradient(150deg,#3a566ccc,#233c52ef 48%,#1a3045fa);color:white;box-shadow:inset 0 1px 1px #ffffff75,inset 0 -1px 2px #142b3f90,0 8px 18px #1c354a25,0 2px 4px #1c354a20;backdrop-filter:blur(18px) saturate(115%);font-size:23px;font-weight:650;white-space:nowrap;transition:transform .15s,box-shadow .15s;transform:none}
.copy:before{content:"";position:absolute;inset:0;height:100%;border-radius:inherit;background:linear-gradient(125deg,#ffffff12,transparent 45%,#ffffff04);border-top:1px solid #ffffff2b;z-index:-1;pointer-events:none}
.copy:hover{transform:translateY(-2px);box-shadow:inset 0 1px 1px #ffffff90,inset 0 -1px 2px #142b3f90,0 12px 23px #1c354a2d,0 3px 5px #1c354a22}
.copy:active{transform:translateY(1px);box-shadow:inset 0 2px 5px #142b3f70,0 3px 8px #1c354a25}
.copy svg{width:28px;height:28px;stroke-width:1.7;flex-shrink:0}
.conversation{flex:1;min-height:140px;padding:0;display:flex;flex-direction:column;border:1px solid #dce3eb;border-radius:var(--r-panel);background:#fff;box-shadow:0 4px 16px #243e5405,0 1px 2px #243e5405;overflow:hidden}
.prompt-text{white-space:pre-wrap;overflow-wrap:anywhere;tab-size:4;color:#293b4d;background:#fff;border:0;border-radius:var(--r-panel) var(--r-panel) 0 0;margin:0;padding:32px max(32px,calc((100% - var(--reading-width))/2)) 24px;font:400 23px/1.75 Pretendard,'Pretendard Variable',sans-serif;overflow:auto;flex:1;min-height:70px;scrollbar-width:thin;scrollbar-color:#abb8c6 transparent;scrollbar-gutter:stable}
.prompt-text::-webkit-scrollbar{width:7px}
.prompt-text::-webkit-scrollbar-thumb{background:#abb8c6;border-radius:8px}
.prompt-text::selection{background:#ccdae8}
.composer-footer{height:64px;min-height:64px;padding:8px 20px 12px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px;background:#fff;flex-shrink:0;cursor:default}
.composer-plus{width:40px;height:40px;display:grid;place-items:center;color:#1e2933;flex:none}
.composer-plus svg{width:21px;height:21px}
.composer-mock{display:block;width:290px;height:42px;max-width:calc(100% - 56px);pointer-events:none;flex-shrink:1}
.skip-link{position:fixed;left:16px;top:-100px;z-index:50;background:#1c3042;color:white;border-radius:8px;padding:14px 20px;text-decoration:none}
.skip-link:focus{top:12px;outline:3px solid var(--accent);outline-offset:3px}
.app:has(.topic-radio:focus-visible) .nav-item{outline:none}
"""

def selected_css():
    out = []
    for i in range(1, 10):
        out.append(
            f'.app:has(#topic-{i}:checked) #page-{i}{{display:flex}}'
            f'.app:has(#topic-{i}:checked) label[for="topic-{i}"]{{background:linear-gradient(145deg,#334f65ed,#1c3348f5);border-color:#526d81;box-shadow:inset 0 1px 1px #ffffff5c,inset 0 -1px 2px #10283c70,0 7px 14px #203c5224;color:white;backdrop-filter:blur(16px)}}'
            f'.app:has(#topic-{i}:checked) label[for="topic-{i}"]:before{{display:block}}'
            f'.app:has(#topic-{i}:checked) label[for="topic-{i}"] .n{{color:#fff}}'
            f'.app:has(#topic-{i}:focus-visible) label[for="topic-{i}"]{{outline:3px solid #b44929;outline-offset:3px}}'
        )
    return "\n".join(out)

MQ = r"""
@media(min-width:1800px){
 :root{--sidebar:326px}
 .brand{font-size:24px;padding:46px 26px 44px}
 .nav-item{font-size:21px;padding:16px 17px}
 main{padding:40px 62px}
 .prompt-page header{gap:20px 24px}
 .heading{min-height:94px}
 h1{font-size:68px}
 .number{font-size:84px;min-width:92px}
 .guide{font-size:23px;margin-left:114px}
 .actions{height:80px;gap:24px}
 .copy{min-width:274px;min-height:80px;font-size:26px}
 .topic-art{height:80px;width:96px}
 .prompt-text{font-size:25px;padding-top:36px}
 .composer-footer{height:68px;min-height:68px}
}
@media(max-width:1400px){
 :root{--sidebar:266px}
 .brand{font-size:20px;padding:34px 20px 32px}
 .nav-item{font-size:17px;padding:12px;gap:10px}
 main{padding:30px 32px}
 .heading{min-height:70px}
 h1{font-size:46px;letter-spacing:-1.6px}
 .number{font-size:60px;min-width:65px}
 .guide{font-size:19px;margin-left:82px}
 .actions{height:68px;gap:16px}
 .copy{min-width:232px;min-height:68px;font-size:21px}
 .topic-art{width:76px;height:68px}
 .prompt-text{font-size:21px;padding-top:28px}
}
@media(max-width:1100px){
 :root{--sidebar:236px}
 .brand{font-size:18px;padding:30px 18px}
 .nav-item{font-size:16px;gap:9px}
 main{padding:24px}
 .prompt-page header{gap:14px 20px}
 .heading{min-height:58px}
 h1{font-size:36px;letter-spacing:-1.3px}
 .number{font-size:48px;min-width:49px}
 .guide{margin-left:62px;font-size:18px}
 .actions{height:64px}
 .copy{min-width:224px;min-height:64px;font-size:20px}
 .topic-art{width:70px;height:64px}
 .prompt-text{padding:24px 28px 20px;font-size:20px}
 .entry{grid-template-columns:minmax(0,1fr);gap:26px}
 .product{order:-1;justify-items:start}
 .shot{width:min(100%,340px);aspect-ratio:16/10;transform:none}
 .shot img.wide{display:block}
 .shot img.tall{display:none}
 .orbit{display:none}
}
@media(max-width:780px){
 .tools{height:40px;padding:0 12px}
 .app{display:flex;flex-direction:column;height:calc(100dvh - 40px)}
 aside{flex-shrink:0;border:0}
 .brand{padding:18px 20px;font-size:20px}
 nav{display:flex;overflow:auto;padding:3px 12px 14px;gap:7px;scrollbar-width:none}
 nav::-webkit-scrollbar{display:none;height:0}
 .nav-item{width:190px;flex-shrink:0;margin:0;font-size:16px;min-height:54px;padding:11px 12px;align-items:center}
 nav hr{width:1px;height:36px;border:0;border-left:1px solid #c5d1df;margin:8px 6px;flex-shrink:0}
 main{padding:18px 16px;flex:1;min-height:0}
 .prompt-page{gap:12px}
 .prompt-page header{grid-template-columns:1fr;grid-template-areas:'heading' 'action';gap:18px;min-height:0;padding:0}
 .heading{min-height:50px;padding:0}
 h1{font-size:32px}
 .number{font-size:44px;min-width:49px}
 .guide{margin:12px 0 0;font-size:17px}
 .actions{justify-self:end;height:60px;gap:16px}
 .copy{min-width:222px;min-height:60px;font-size:20px}
 .topic-art{width:64px;height:60px}
 .prompt-text{padding:24px 22px 18px;font-size:18px;line-height:1.7;border-radius:24px 24px 0 0}
 .composer-footer{height:60px;min-height:60px;padding:6px 14px 8px 16px}
 .composer-mock{height:40px}
 .conversation{min-height:130px}
 .cover{padding:0 20px}
 .mast{min-height:64px}
 .intro h1{font-size:clamp(38px,10.5vw,54px)}
 .form{grid-template-columns:minmax(0,1fr) minmax(0,.8fr);gap:8px}
 .go{grid-column:1/-1;margin-top:4px}
 .foot{font-size:11px}
}
@media(max-width:359px){
 .actions{width:100%}
 .topic-art{display:none}
 .copy{width:100%;min-width:0}
 .guide{font-size:16px}
 h1{font-size:29px}
 .number{font-size:40px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important;scroll-behavior:auto!important}}
"""

def build():
    prompts = []
    for i in range(1, 10):
        prompts.append(io.open(SRC / f"p{i}.txt", encoding="utf-8").read())

    nav = []
    for i, t in enumerate(TITLES, 1):
        if i in (4, 5, 8):
            nav.append("<hr>")
        nav.append(f'<label class="nav-item" for="topic-{i}"><span class="n">{i:02d}</span><span>{esc(t)}</span></label>')
    nav_html = "\n".join(nav)

    radios = "\n".join(
        f'<input class="topic-radio" type="radio" name="topic" id="topic-{i}" aria-label="{i:02d} {esc(t)}"{" checked" if i==1 else ""}>'
        for i, t in enumerate(TITLES, 1))

    pages = []
    for i, t in enumerate(TITLES, 1):
        pages.append(f"""<article class="prompt-page" id="page-{i}" aria-labelledby="title-{i}"><header><div class="heading-group"><div class="heading"><span class="number" aria-hidden="true">{i:02d}</span><h1 id="title-{i}">{esc(t)}</h1></div><div class="guide">{GUIDE}</div></div><div class="actions"><div class="topic-art" aria-hidden="true">{SVGS[i-1]}</div><button class="copy" data-copy="{i-1}">{COPY_ICON}<span>프롬프트 복사</span></button></div></header><section class="conversation" aria-label="프롬프트"><pre class="prompt-text" tabindex="0" aria-label="프롬프트 전문">{esc(prompts[i-1])}</pre>{COMPOSER}</section></article>""")
    pages_html = "\n".join(pages)

    html = f"""<!doctype html>
<html lang="ko" data-type="software" data-radius="soft" data-buttons="solid">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>더콘텐츠스쿨 | 오현주 강사</title>
<meta name="description" content="더콘텐츠스쿨 오현주 강사의 주스 사진 연출 프롬프트 9개를 읽고 전문을 복사하는 강의 화면">
<meta name="page-type" content="software">
<meta name="site-kind" content="software">
<meta name="theme-color" content="#061c4c">
<link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E%F0%9F%A7%83%3C/text%3E%3C/svg%3E">
<style>
{CSS}
{selected_css()}
{MQ}
</style>
</head>
<body>

<div class="cover" id="gate">
  <div class="mast">
    <div class="mark"><b>THE CONTENTS SCHOOL</b><span>더콘텐츠스쿨</span></div>
    <div class="mark"><span>오현주 강사</span></div>
  </div>
  <div class="entry">
    <div class="intro">
      <p class="kicker">1–2교시 · 프롬프트북</p>
      <h1>주스 한 병,<br><em>광고 한 장</em></h1>
      <p class="lead">매장에서 찍은 주스병 사진 한 장이면 충분합니다. 사진을 첨부하고, 프롬프트 9개를 그대로 복사해 붙여넣는 것만으로 대표사진부터 잡지 표지까지 만들 수 있습니다.</p>
      <form class="form" id="loginForm" autocomplete="off">
        <div class="field">
          <label for="uid">아이디</label>
          <input id="uid" name="uid" type="text" placeholder="아이디" inputmode="text" autocapitalize="none" spellcheck="false">
        </div>
        <div class="field">
          <label for="pin">PIN</label>
          <input id="pin" name="pin" type="password" placeholder="6자리" inputmode="numeric" maxlength="8">
        </div>
        <button class="go" type="submit">입장하기</button>
      </form>
      <p class="err" id="loginErr" role="alert"></p>
      <p class="hint">수업 시간에 안내한 아이디와 PIN을 입력해 주세요.<br>입장한 브라우저는 새로 고쳐도 그대로 유지되고, 오른쪽 위 ‘로그아웃’으로 나갈 수 있습니다.</p>
    </div>
    <div class="product">
      <div class="studio">
        <div class="bloom" aria-hidden="true"></div>
        <div class="orbit" aria-hidden="true"></div>
        <figure class="shot"><img class="tall" src="assets/juice-bottle.jpg" alt="햇살 아래 놓인 오렌지 주스병" width="750" height="1024" fetchpriority="high"><img class="wide" src="assets/juice-wide.jpg" alt="햇살 아래 놓인 오렌지 주스병" width="1200" height="800" loading="lazy"></figure>
      </div>
      <p class="cap">ORANGE · COLD PRESSED · 1 BOTTLE</p>
    </div>
  </div>
  <div class="foot"><span>THE CONTENTS SCHOOL · 오현주</span><span>PHOTO PROMPT BOOK · VOL. 01</span></div>
</div>

<div id="classroom" hidden>
<div class="tools"><button type="button" id="logout">로그아웃</button></div>
<a class="skip-link" href="#prompt-main">프롬프트로 건너뛰기</a>
<div class="app">
{radios}
<aside><div class="brand">더콘텐츠스쿨 | 오현주 강사</div><nav aria-label="프롬프트 목차">
{nav_html}
</nav></aside>
<main id="prompt-main">
{pages_html}
<div id="status" class="sr-only" role="status" aria-live="polite"></div>
</main>
</div>
</div>

<script>
(function(){{
  'use strict';
  var KEY='tcs_juice_ok';
  var HASH='f798ec6a0bb2792b7b2953a336f4062c1024abbfcf0f8898c5465621b0eb0df4';
  var gate=document.getElementById('gate'), room=document.getElementById('classroom');
  var form=document.getElementById('loginForm'), err=document.getElementById('loginErr');
  var uid=document.getElementById('uid'), pin=pin0();
  function pin0(){{return document.getElementById('pin');}}
  function digest(t){{var d=new TextEncoder().encode(t);return crypto.subtle.digest('SHA-256',d).then(function(b){{return Array.prototype.map.call(new Uint8Array(b),function(x){{return ('0'+x.toString(16)).slice(-2);}}).join('');}});}}
  function show(){{var ok=false;try{{ok=sessionStorage.getItem(KEY)==='1';}}catch(e){{}}
    if(ok){{gate.hidden=true;room.hidden=false;}}else{{gate.hidden=false;room.hidden=true;}}}}
  function enter(){{gate.hidden=true;room.hidden=false;}}
  show();
  form.addEventListener('submit',function(e){{
    e.preventDefault();
    var v=(uid.value||'').trim().toLowerCase(); if(v.normalize) v=v.normalize('NFC');
    var p=(pin.value||'').trim();
    if(!v || !/^[0-9]+$/.test(p)){{err.textContent='아이디와 숫자 PIN을 모두 입력해 주세요.';pin.focus();return;}}
    if(!(window.crypto && crypto.subtle)){{err.textContent='이 브라우저에서는 로그인을 사용할 수 없습니다. 크롬·엣지·사파리 최신 버전으로 열어 주세요.';return;}}
    digest(v+'|'+p).then(function(h){{
      if(h===HASH){{
        try{{sessionStorage.setItem(KEY,'1');}}catch(x){{}}
        err.textContent='';enter();
      }}else{{
        err.textContent='아이디나 PIN이 맞지 않습니다. 수업 안내를 다시 확인해 주세요.';
        pin.value='';pin.focus();
      }}
    }});
  }});
  document.getElementById('logout').addEventListener('click',function(){{
    try{{sessionStorage.removeItem(KEY);}}catch(e){{}}
    room.hidden=true;gate.hidden=false;err.textContent='';uid.value='';pin.value='';uid.focus();
    window.scrollTo(0,0);
  }});

  var busy=false;
  function reset(){{
    document.querySelectorAll('.copy span').forEach(function(s){{s.textContent='프롬프트 복사';}});
    document.querySelectorAll('.prompt-text').forEach(function(p){{p.scrollTop=0;}});
    document.getElementById('status').textContent='';
  }}
  document.querySelectorAll('.topic-radio').forEach(function(r){{r.addEventListener('change',reset);}});
  document.querySelectorAll('[data-copy]').forEach(function(b){{
    b.addEventListener('click',async function(){{
      if(busy)return; busy=true;
      var pre=b.closest('article').querySelector('.prompt-text');
      var text=pre.textContent;
      var ok=false;
      try{{await navigator.clipboard.writeText(text);ok=true;}}
      catch(e){{
        try{{
          var t=document.createElement('textarea');t.value=text;
          t.style.cssText='position:fixed;left:-9999px;top:0';document.body.appendChild(t);t.select();
          ok=document.execCommand('copy');t.remove();
        }}catch(e2){{ok=false;}}
      }}
      b.querySelector('span').textContent=ok?'복사했어요':'Ctrl+C로 복사';
      document.getElementById('status').textContent=ok?'프롬프트 전문을 복사했어요':'프롬프트를 선택했어요. Ctrl+C로 복사해주세요';
      if(!ok){{
        var r=document.createRange();r.selectNodeContents(pre);
        var sel=getSelection();sel.removeAllRanges();sel.addRange(r);
      }}
      setTimeout(function(){{b.querySelector('span').textContent='프롬프트 복사';busy=false;}},1800);
    }});
  }});
}})();
</script>
</body>
</html>
"""
    out = BASE / "index.html"
    io.open(out, "w", encoding="utf-8").write(html)
    print("wrote", out, len(html), "chars")

if __name__ == "__main__":
    build()
