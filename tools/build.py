#!/usr/bin/env python3
"""Tạo web tĩnh song ngữ, chuẩn SEO, từ MỘT file nội dung JSON.

Cách dùng:
    python3 build.py site.json            # tạo web vào thư mục dist/ cạnh site.json
    python3 build.py site.json --out web  # chọn thư mục ra
    python3 build.py site.json --domain https://tenmien.com   # đổi tên miền khi build

Kết quả: index.html (ngôn ngữ chính), /<lang>/index.html (ngôn ngữ khác), og.png, logo.png,
404.html, robots.txt, sitemap.xml, _headers, _redirects (cho Cloudflare Pages).
Cuối cùng in báo cáo kiểm tra SEO. Cấu trúc JSON: xem examples/ và SKILL.md.
"""
import argparse, datetime, html, json, os, re, sys

e = html.escape
TODAY = datetime.date.today().isoformat()

# ---------- hình minh họa nhỏ cho thẻ (SVG 300x130); {a}=nền, {b}=màu chính ----------
SCENES = {
 "lake": '<rect width="300" height="130" fill="{a}"/><path d="M0 80 Q80 50 160 70 T300 60 V130 H0Z" fill="{b}"/><ellipse cx="150" cy="100" rx="110" ry="16" fill="#9fb6d8"/>',
 "hill": '<rect width="300" height="130" fill="{a}"/><path d="M0 90 Q100 30 200 70 T300 50 V130 H0Z" fill="{b}"/><path d="M0 110 Q150 80 300 105 V130 H0Z" fill="#1d3a2c"/>',
 "tea": '<rect width="300" height="130" fill="{a}"/>' + "".join(f'<path d="M0 {60+i*18} Q150 {40+i*18} 300 {62+i*18}" stroke="{{b}}" stroke-width="10" fill="none"/>' for i in range(4)),
 "fall": '<rect width="300" height="130" fill="{a}"/><path d="M0 130 V40 Q60 20 120 40 V130Z M180 130 V30 Q240 10 300 40 V130Z" fill="{b}"/><rect x="128" y="30" width="44" height="100" fill="#cfe3f0"/>',
 "town": '<rect width="300" height="130" fill="{a}"/>' + "".join(f'<rect x="{x}" y="{60-i%2*20}" width="40" height="{70+i%2*20}" fill="{{b}}"/><path d="M{x-4} {60-i%2*20} L{x+20} {40-i%2*20} L{x+44} {60-i%2*20}Z" fill="#c2553a"/>' for i,x in enumerate([20,70,120,170,220])),
 "flower": '<rect width="300" height="130" fill="{a}"/>' + "".join(f'<circle cx="{x}" cy="{80+i%2*15}" r="16" fill="{{b}}"/><circle cx="{x}" cy="{80+i%2*15}" r="5" fill="#f2b632"/>' for i,x in enumerate([40,100,160,220,270])),
 "dune": '<rect width="300" height="130" fill="#fbe3c0"/><circle cx="230" cy="38" r="18" fill="#f2b632"/><path d="M0 75 H300 V95 H0Z" fill="#4f8fb5"/><path d="M0 130 V100 Q70 60 150 96 Q220 70 300 92 V130Z" fill="#d9813f"/><path d="M0 130 V112 Q100 92 190 114 T300 110 V130Z" fill="#b8612b"/>',
 "island": '<rect width="300" height="130" fill="#d6ecf4"/><path d="M0 80 H300 V130 H0Z" fill="#2f7fa6"/><path d="M90 82 Q150 40 210 82Z" fill="#3f7a4f"/><path d="M80 84 H220" stroke="#f3e2b5" stroke-width="5"/><path d="M30 105 H70 M200 112 H260" stroke="#ffffff88" stroke-width="3"/>',
 "volcano": '<rect width="300" height="130" fill="#e3ecd9"/><path d="M40 100 L110 40 H150 L220 100Z" fill="#5d6b4c"/><path d="M110 40 Q130 52 150 40" fill="#3d4a33"/><path d="M0 130 V100 H300 V130Z" fill="#2f6f77"/><path d="M0 104 Q60 96 120 104 T300 102" stroke="#9fd0d6" stroke-width="3" fill="none"/>',
 "sea": '<rect width="300" height="130" fill="{a}"/><circle cx="70" cy="40" r="16" fill="#f2b632"/><path d="M0 70 H300 V130 H0Z" fill="{b}"/><path d="M0 92 Q40 84 80 92 T160 92 T240 92 T320 92" stroke="#ffffff88" stroke-width="3" fill="none"/>',
 "food": '<rect width="300" height="130" fill="{a}"/><ellipse cx="150" cy="92" rx="92" ry="24" fill="{b}"/><ellipse cx="150" cy="84" rx="78" ry="18" fill="#fff6e3"/><path d="M110 60 Q120 40 112 24 M150 58 Q160 38 152 22 M190 60 Q200 40 192 24" stroke="#b9a99a" stroke-width="4" fill="none"/>',
 "coffee": '<rect width="300" height="130" fill="{a}"/><path d="M110 50 H190 L182 112 H118Z" fill="{b}"/><path d="M190 64 Q216 66 212 86 Q208 100 186 98" stroke="{b}" stroke-width="8" fill="none"/><path d="M135 40 Q145 26 138 14 M162 40 Q172 26 165 14" stroke="#b9a99a" stroke-width="4" fill="none"/>',
 "house": '<rect width="300" height="130" fill="{a}"/><path d="M90 70 L150 26 L210 70Z" fill="#c2553a"/><rect x="104" y="70" width="92" height="50" fill="{b}"/><rect x="140" y="88" width="22" height="32" fill="#fff6e3"/>',
 "pin": '<rect width="300" height="130" fill="{a}"/><path d="M150 112 C120 80 118 66 118 56 A32 32 0 0 1 182 56 C182 66 180 80 150 112Z" fill="{b}"/><circle cx="150" cy="56" r="12" fill="{a}"/>',
}
TONES = [("#e9e1f5","#8f86b8"),("#dfeadf","#4f7a5c"),("#fbe8c8","#d79b3a"),("#dce7f1","#5f7d9e")]

def scene(key, i):
    a, b = TONES[i % len(TONES)]
    return SCENES.get(key, SCENES["pin"]).format(a=a, b=b)

# ---------- ảnh lớn đầu trang ----------
def hero_svg(kind, sky):
    pine = '<symbol id="pine" viewBox="0 0 40 100"><rect x="18" y="78" width="4" height="22" fill="#2b1f17"/><path d="M20 0 L34 30 H27 L38 55 H29 L40 82 H0 L11 55 H2 L13 30 H6Z"/></symbol>'
    sun = '<radialGradient id="sun" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#fff6d6"/><stop offset=".5" stop-color="#ffd98a"/><stop offset="1" stop-color="#ffd98a" stop-opacity="0"/></radialGradient>'
    if kind == "sea":
        return ('<svg viewBox="0 0 1200 720" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>' + sun +
          '<linearGradient id="sw" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5fa7c7"/><stop offset="1" stop-color="#1f5e7a"/></linearGradient></defs>'
          '<circle cx="820" cy="300" r="200" fill="url(#sun)"/><path d="M0 420 H1200 V720 H0Z" fill="url(#sw)"/>'
          '<g class="mist" stroke="#ffffff66" stroke-width="4" fill="none"><path d="M0 470 Q100 455 200 470 T400 470 T600 470 T800 470 T1000 470 T1200 470"/><path d="M0 540 Q120 522 240 540 T480 540 T720 540 T960 540 T1200 540"/></g>'
          '<path d="M0 620 Q300 560 600 610 T1200 600 V720 H0Z" fill="#e9cf9c"/><path d="M0 670 Q400 630 800 668 T1200 660 V720 H0Z" fill="#d7b67a"/></svg>')
    if kind == "plain":
        return ""
    return ('<svg viewBox="0 0 1200 720" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><defs>' + sun +
      '<linearGradient id="lake" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9fb6d8"/><stop offset="1" stop-color="#3d5a6e"/></linearGradient>' + pine + '</defs>'
      '<circle cx="820" cy="250" r="190" fill="url(#sun)"/>'
      '<path d="M0 420 Q180 330 360 380 T720 350 T1200 330 V720 H0Z" fill="#8f86b8"/>'
      '<path d="M0 470 Q220 390 430 440 T860 410 T1200 430 V720 H0Z" fill="#5f6f8e"/>'
      '<g class="mist" opacity=".55" fill="#fff"><ellipse cx="300" cy="455" rx="320" ry="26"/><ellipse cx="960" cy="430" rx="300" ry="22"/></g>'
      '<path d="M0 520 Q260 450 520 500 T1200 480 V720 H0Z" fill="#33543f"/>'
      '<g fill="#26452f"><use href="#pine" x="60" y="420" width="44" height="110"/><use href="#pine" x="110" y="440" width="36" height="90"/><use href="#pine" x="900" y="400" width="48" height="120"/><use href="#pine" x="960" y="425" width="38" height="96"/><use href="#pine" x="1040" y="410" width="44" height="110"/><use href="#pine" x="1110" y="432" width="34" height="88"/></g>'
      '<path d="M300 600 Q600 560 900 600 Q860 650 600 652 Q340 650 300 600Z" fill="url(#lake)"/><path d="M380 606 Q600 586 820 606" stroke="#ffffff66" stroke-width="3" fill="none"/>'
      '<path d="M0 600 Q150 560 300 600 Q340 650 600 652 Q860 650 900 600 Q1050 560 1200 590 V720 H0Z" fill="#1d3a2c"/>'
      '<g fill="#132a1f"><use href="#pine" x="10" y="470" width="70" height="170"/><use href="#pine" x="70" y="510" width="54" height="130"/><use href="#pine" x="180" y="520" width="50" height="120"/><use href="#pine" x="1000" y="490" width="66" height="160"/><use href="#pine" x="1080" y="470" width="76" height="190"/><use href="#pine" x="1150" y="520" width="52" height="130"/></g>'
      '<g fill="#f2b632"><circle cx="250" cy="650" r="7"/><circle cx="268" cy="660" r="6"/><circle cx="234" cy="664" r="5"/><circle cx="960" cy="660" r="7"/><circle cx="978" cy="648" r="6"/></g></svg>')

# ---------- các loại mục (section) ----------
def head(s, cls=""):
    out = f'<section class="band {cls} {s.get("style","")}"' + (f' id="{e(s["id"])}"' if s.get("id") else "") + '><div class="wrap">'
    if s.get("title"): out += f'<h2>{e(s["title"])}</h2>'
    if s.get("lead"): out += f'<p class="lead">{e(s["lead"])}</p>'
    return out

def r_facts(s):
    return (f'<section class="band facts {s.get("style","dark")}"><div class="wrap fgrid">' +
            "".join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in s["items"]) + '</div></section>')

def r_cards(s):
    out = head(s)
    sid = s.get("id", "cards")
    if s.get("filter"):
        cats = [s.get("all_label", "Tất cả")] + list(dict.fromkeys(i["tag"] for i in s["items"]))
        out += (f'<div class="filters" data-for="{e(sid)}" role="group" aria-label="{e(s.get("filter_label","Lọc"))}">' +
                "".join(f'<button type="button" aria-pressed="{"true" if k==0 else "false"}" data-c="{e(c)}">{e(c)}</button>' for k, c in enumerate(cats)) + '</div>')
    out += f'<div class="grid {e(s.get("size","md"))}" data-grid="{e(sid)}">'
    for i, it in enumerate(s["items"]):
        out += (f'<article class="card{" hi" if it.get("highlight") else ""}" data-c="{e(it.get("tag",""))}">'
                f'<div class="art"><svg viewBox="0 0 300 130" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{scene(it.get("scene","pin"), i)}</svg></div>'
                '<div class="body">' + (f'<span class="tag">{e(it["tag"])}</span>' if it.get("tag") else "") +
                f'<h3>{e(it["name"])}</h3><p>{e(it.get("text",""))}</p>')
        if it.get("link"): out += f'<a class="more" href="{e(it["link"]["href"])}">{e(it["link"]["label"])} →</a>'
        elif it.get("note"): out += f'<span class="soon">{e(it["note"])}</span>'
        out += '</div></article>'
    return out + '</div></div></section>'

def r_numbered(s):
    return head(s) + '<ul class="flist">' + "".join(
        f'<li><span class="dot">{k+1}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for k, (a, b) in enumerate(s["items"])) + '</ul></div></section>'

def r_tabs(s):
    sid = e(s.get("id", "tabs"))
    out = head(s) + f'<div class="tabs" role="tablist" data-tabs="{sid}">'
    out += "".join(f'<button type="button" role="tab" id="{sid}-t{k}" aria-controls="{sid}-p{k}" aria-selected="{"true" if k==0 else "false"}" tabindex="{0 if k==0 else -1}">{e(t["label"])}</button>' for k, t in enumerate(s["tabs"]))
    out += '</div>'
    for k, t in enumerate(s["tabs"]):
        out += (f'<ol class="day" id="{sid}-p{k}" role="tabpanel" aria-labelledby="{sid}-t{k}"{"" if k==0 else " hidden"}>' +
                "".join(f'<li><time>{e(a)}</time><div><h3>{e(b)}</h3><p>{e(c)}</p></div></li>' for a, b, c in t["rows"]) + '</ol>')
    return out + '</div></section>'

def r_calendar(s):
    out = head(s, "season") + '<div class="scroll"><div class="months" style="--n:' + str(len(s["cells"])) + '">'
    for c in s["cells"]:
        out += f'<div class="mo {"wet" if c.get("alt") else "dry"}"><b>{e(c["label"])}</b>' + "".join(f'<i>{e(x)}</i>' for x in c.get("tags", [])) + '</div>'
    out += '</div></div>'
    if s.get("legend"): out += f'<div class="legend"><span>{e(s["legend"][0])}</span><span class="w">{e(s["legend"][1])}</span></div>'
    return out + '</div></section>'

def r_info(s):
    return head(s) + '<div class="go">' + "".join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in s["items"]) + '</div></div></section>'

def r_faq(s):
    return head(s, "faq") + "".join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in s["items"]) + '</div></section>'

def r_posts(s):
    out = head(s) + '<div class="plist">'
    for p in s["items"]:
        t = f'<a href="{e(p["href"])}">{e(p["title"])}</a>' if p.get("href") else e(p["title"])
        out += f'<article><small>{e(p.get("tag",""))}</small><h3>{t}</h3><p>{e(p.get("text",""))}</p></article>'
    out += '</div>' + (f'<p class="note">{e(s["note"])}</p>' if s.get("note") else "")
    return out + '</div></section>'

RENDER = {"facts": r_facts, "cards": r_cards, "numbered": r_numbered, "tabs": r_tabs,
          "calendar": r_calendar, "info": r_info, "faq": r_faq, "posts": r_posts}

CSS = """
:root{color-scheme:light dark;--bg:light-dark(%(bg_l)s,%(bg_d)s);--ink:light-dark(#17261e,#eef1ec);--mute:light-dark(#4d5c53,#b4c0b8);--pri:%(pri)s;--soft:light-dark(%(soft_l)s,%(soft_d)s);--acc:%(acc)s;--card:light-dark(#fff,#18251e);--line:light-dark(#ddd6ea,#2c3b33);--hl:light-dark(%(pri)s,%(acc)s)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 "%(font)s",system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{line-height:1.1;text-wrap:balance;margin:0 0 .4em}h2{font-size:clamp(28px,4vw,40px);font-weight:800}h3{font-size:19px;font-weight:600}
p{max-width:68ch}a{color:inherit}
html:lang(ko),html:lang(ja),html:lang(zh){word-break:keep-all;overflow-wrap:anywhere}html{scroll-padding-top:72px;scroll-behavior:smooth}
.band{padding:clamp(36px,5vw,72px) max(5vw,16px)}.wrap{max-width:1240px;margin:0 auto}.lead{color:var(--mute);font-size:17px;margin:0 0 28px}
.band.soft{background:var(--soft)}.band.dark{background:var(--pri);color:#fff}.band.dark .lead{color:#d7e3db}
.scroll{overflow-x:auto}
.skip{position:absolute;left:-999px;top:8px;z-index:20;background:var(--acc);color:#1d1a10;padding:10px 16px;border-radius:8px}.skip:focus{left:8px}
nav{position:sticky;top:0;z-index:10;background:var(--pri);color:#fff;display:flex;gap:12px;align-items:center;flex-wrap:wrap;padding:10px max(5vw,16px)}
nav .logo{font-weight:800;font-size:19px;text-decoration:none;margin-right:auto;gap:.3em}nav .logo span{color:var(--acc)}
nav .links{display:flex;gap:2px;flex-wrap:wrap}nav a{text-decoration:none;padding:8px 10px;border-radius:8px;font-size:15px;min-height:44px;display:flex;align-items:center}
nav .links a:hover,nav a:focus-visible{background:#ffffff22;outline:none}
nav .lang{border:1px solid #fff8;font-weight:600}nav .lang:hover{background:var(--acc);color:#1d1a10}
@media(max-width:760px){nav .links{order:3;width:100%%;overflow-x:auto;flex-wrap:nowrap}nav .links a{flex:none}}
.hero{position:relative;background:linear-gradient(%(sky)s);color:#fff;min-height:min(86vh,720px);display:flex;align-items:flex-end;overflow:hidden}
.hero.plain{min-height:auto;background:var(--pri)}
.hero svg{position:absolute;inset:0;width:100%%;height:100%%}
.hero .txt{position:relative;padding:clamp(28px,5vw,64px) max(5vw,16px);max-width:1240px;margin:0 auto;width:100%%}
.hero h1{font-size:clamp(38px,6.5vw,72px);font-weight:800;text-shadow:0 2px 18px #0004;margin-bottom:.2em}
.hero p{font-size:18px;max-width:56ch;text-shadow:0 1px 8px #0006}
.btn{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:999px;background:var(--acc);color:#1d1a10;font-weight:600;text-decoration:none;margin:8px 10px 0 0}
.btn.ghost{background:#ffffff26;color:#fff;border:1px solid #fff8}
.mist{animation:drift 26s ease-in-out infinite alternate}@keyframes drift{to{transform:translateX(-60px)}}
.fgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,200px),1fr));gap:24px}
.fgrid b{display:block;font-size:clamp(24px,2.6vw,32px);font-weight:800;color:var(--acc)}.fgrid span{color:#d7e3db}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%%,270px),1fr));gap:20px}.grid.sm{grid-template-columns:repeat(auto-fit,minmax(min(100%%,200px),1fr));gap:14px}
.card{background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;display:flex;flex-direction:column}.card[hidden]{display:none}.card.hi{border:2px solid var(--acc)}
.card .art{height:125px;position:relative}.card .art svg{position:absolute;inset:0;width:100%%;height:100%%}
.card .body{padding:16px 18px 20px;display:flex;flex-direction:column;gap:6px;flex:1}.card p{margin:0;color:var(--mute);font-size:15px;flex:1}
.tag{align-self:flex-start;font-size:13px;padding:3px 10px;border-radius:999px;background:var(--soft)}
.more{font-weight:600;color:var(--hl);text-decoration:none;min-height:44px;display:flex;align-items:center}.more:hover{text-decoration:underline}
.soon{font-size:13px;color:var(--mute);min-height:44px;display:flex;align-items:center}
.filters{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:20px}
.filters button,.tabs button{font:inherit;font-size:15px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}
.filters button[aria-pressed=true]{background:var(--pri);color:#fff;border-color:var(--pri)}
.filters button:focus-visible,.tabs button:focus-visible,summary:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
.flist{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,300px),1fr));gap:0 40px;list-style:none;padding:0;margin:0}
.flist li{display:flex;gap:14px;padding:16px 0;border-bottom:1px solid var(--line)}
.flist .dot{flex:none;width:44px;height:44px;border-radius:50%%;background:var(--pri);color:var(--acc);display:grid;place-items:center;font-weight:800}
.flist p,.day p,.go p,.plist p{margin:2px 0 0;color:var(--mute);font-size:15px}
.tabs{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:18px}.tabs button{font-weight:600;border-radius:12px;padding:0 20px}
.tabs button[aria-selected=true]{background:var(--acc);border-color:var(--acc);color:#1d1a10}
.day{list-style:none;margin:0;padding:0;max-width:820px}.day[hidden]{display:none}
.day li{display:grid;grid-template-columns:104px 1fr;gap:16px;padding:14px 0;border-bottom:1px solid var(--line)}
.day time{font-weight:800;font-size:19px;color:var(--hl);white-space:nowrap}
.months{display:grid;grid-template-columns:repeat(var(--n),minmax(78px,1fr));gap:6px;min-width:calc(var(--n)*80px)}
.mo{border-radius:12px;padding:12px 10px;min-height:150px;display:flex;flex-direction:column;gap:6px;font-size:13px}
.mo b{font-size:16px}.mo.dry{background:#ffffff1a}.mo.wet{background:#00000033}
.band:not(.dark) .mo.dry{background:var(--soft)}.band:not(.dark) .mo.wet{background:var(--line)}
.mo i{font-style:normal;background:var(--acc);color:#1d1a10;border-radius:6px;padding:2px 6px;align-self:flex-start}
.legend{display:flex;gap:18px;flex-wrap:wrap;margin-top:14px;font-size:14px}
.legend span::before{content:"";display:inline-block;width:14px;height:14px;border-radius:4px;margin-right:6px;vertical-align:-2px;background:#ffffff1a}.legend span.w::before{background:#00000055}
.go,.plist{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,260px),1fr));gap:20px}
.go div,.plist article{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:20px}
.plist small{color:var(--mute)}.note{font-size:13px;color:var(--mute);margin-top:16px}
.faq details{max-width:820px;background:var(--card);border:1px solid var(--line);border-radius:14px;margin-bottom:10px}
.faq summary{cursor:pointer;font-weight:600;padding:14px 18px;min-height:44px;font-size:17px}
.faq details p{margin:0;padding:0 18px 16px;color:var(--mute)}
footer{background:color-mix(in srgb,var(--pri) 80%%,#000);color:#c9d6cd;padding:40px max(5vw,16px);font-size:15px}
footer .wrap{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%%,220px),1fr));gap:24px}
footer b{color:#fff;display:block;margin-bottom:6px}footer a{color:#c9d6cd;display:block;padding:4px 0}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}html{scroll-behavior:auto}}
"""

JS = """<script>
{
document.querySelectorAll('.filters').forEach(function(f){
  const grid=document.querySelector('[data-grid="'+f.dataset.for+'"]');
  f.addEventListener('click',function(ev){
    const b=ev.target.closest('button');if(!b)return;const all=f.firstElementChild===b;
    f.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-pressed',String(x===b))});
    grid.querySelectorAll('.card').forEach(function(c){c.hidden=!all&&c.dataset.c!==b.dataset.c});
  });
});
document.querySelectorAll('[data-tabs]').forEach(function(tl){
  const tabs=Array.from(tl.querySelectorAll('[role=tab]'));
  function pick(i){tabs.forEach(function(t,j){t.setAttribute('aria-selected',String(j===i));t.tabIndex=j===i?0:-1;document.getElementById(t.getAttribute('aria-controls')).hidden=j!==i});tabs[i].focus()}
  tabs.forEach(function(t,i){t.addEventListener('click',function(){pick(i)})});
  tl.addEventListener('keydown',function(ev){const i=tabs.findIndex(function(t){return t.getAttribute('aria-selected')==='true'});
    if(ev.key==='ArrowRight')pick((i+1)%tabs.length);if(ev.key==='ArrowLeft')pick((i+tabs.length-1)%tabs.length)});
});
}
</script>"""

def lang_path(site, code):
    return "/" if code == site["langs"][0] else f"/{code}/"

def build_page(site, code):
    p = site["pages"][code]; D = site["domain"].rstrip("/"); brand = site["brand"]
    th = site.get("theme", {})
    is_default = code == site["langs"][0]; rel = "" if is_default else "../"
    url = D + lang_path(site, code)
    css = CSS % dict(bg_l=th.get("bg_light","#f7f5fb"), bg_d=th.get("bg_dark","#101a15"), pri=th.get("primary","#1d3a2c"),
                     soft_l=th.get("soft_light","#e6def4"), soft_d=th.get("soft_dark","#2a2438"), acc=th.get("accent","#f2b632"),
                     font=p.get("font", site.get("font","Be Vietnam Pro")), sky=",".join(th.get("sky",["#f9d9a8","#e8c9e6","#b7a6d9"])))
    alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{D}{lang_path(site,c)}">' for c in site["langs"])
    xdef = site.get("x_default", site["langs"][0])
    alts += f'<link rel="alternate" hreflang="x-default" href="{D}{lang_path(site,xdef)}">'
    other = [c for c in site["langs"] if c != code]
    switch = "".join(f'<a class="lang" href="{rel}{"" if c==site["langs"][0] else c+"/"}index.html" hreflang="{c}" lang="{c}">{e(site["pages"][c].get("lang_label",c.upper()))}</a>' for c in other)
    secs = p["sections"]
    nav = "".join(f'<a href="#{e(s["id"])}">{e(s["nav"])}</a>' for s in secs if s.get("nav") and s.get("id"))
    first_id = next((s["id"] for s in secs if s.get("id")), "")
    body = "".join(RENDER[s["type"]](s) for s in secs)
    btns = "".join(f'<a class="btn{" ghost" if b.get("ghost") else ""}" href="{e(b["href"])}">{e(b["label"])}</a>' for b in p.get("buttons", []))
    kind = site.get("hero_scene", "mountains")
    hero = f'<header class="hero{" plain" if kind=="plain" else ""}" id="top">{hero_svg(kind, th.get("sky"))}<div class="txt"><h1>{e(p["h1"])}</h1><p>{e(p["hero"])}</p>{btns}</div></header>'
    ft = p.get("footer", {})
    cols = "".join(f'<div><b>{e(c["title"])}</b>' + (f'<span>{e(c["text"])}</span>' if c.get("text") else "") +
                   "".join(f'<a href="{e(h)}">{e(l)}</a>' for l, h in c.get("links", [])) + '</div>' for c in ft.get("cols", []))
    footer = f'<footer><div class="wrap"><div><b>{e(brand)}</b>{e(ft.get("about",""))}<br><small>© {TODAY[:4]} {e(brand)}</small></div>{cols}</div></footer>'
    # dữ liệu cấu trúc
    graph = [{"@type":"Organization","@id":D+"/#org","name":brand,"url":D+"/","logo":D+"/logo.png"},
             {"@type":"WebSite","@id":D+"/#website","url":D+"/","name":brand,"inLanguage":site["langs"],"publisher":{"@id":D+"/#org"}},
             {"@type":"WebPage","@id":url+"#page","url":url,"name":p["title"],"description":p["desc"],"inLanguage":code,
              "isPartOf":{"@id":D+"/#website"},"primaryImageOfPage":D+"/og.png","dateModified":TODAY}]
    faqs = [qa for s in secs if s["type"] == "faq" for qa in s["items"]]
    if faqs:
        graph.append({"@type":"FAQPage","inLanguage":code,"mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in faqs]})
    graph += p.get("ld_extra", [])
    ld = json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False).replace("</", "<\\/")
    pri = th.get("primary","#1d3a2c"); acc = th.get("accent","#f2b632")
    icon = ("data:image/svg+xml," + ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 40'><rect width='40' height='40' rx='8' fill='%s'/>"
            "<g fill='%s'><circle cx='20' cy='11' r='6'/><circle cx='28.5' cy='17' r='6'/><circle cx='25.5' cy='27' r='6'/><circle cx='14.5' cy='27' r='6'/><circle cx='11.5' cy='17' r='6'/></g><circle cx='20' cy='20' r='4.5' fill='#fff'/></svg>" % (pri, acc)).replace("#","%23").replace("<","%3C").replace(">","%3E"))
    font_q = p.get("font", site.get("font","Be Vietnam Pro")).replace(" ","+")
    locs = site.get("locales", {})
    vf = site.get("verify", {})
    names = {"google":"google-site-verification","naver":"naver-site-verification","bing":"msvalidate.01"}
    verify = "".join(f'<meta name="{names[k]}" content="{e(v)}">' for k, v in vf.items() if v and k in names)
    alt_loc = "".join(f'<meta property="og:locale:alternate" content="{locs.get(c,c)}">' for c in other)
    return f"""<!DOCTYPE html>
<html lang="{code}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(p["title"])}</title>
{f'<meta name="claude:search" content="{e(site["search"])}">' if site.get("search") else ""}
<meta name="description" content="{e(p["desc"])}">
<meta name="robots" content="index,follow,max-image-preview:large">
{verify}
<link rel="canonical" href="{url}">
{alts}
<meta property="og:type" content="website"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(p.get("og_title",p["title"]))}"><meta property="og:description" content="{e(p["desc"])}">
<meta property="og:locale" content="{locs.get(code,code)}">{alt_loc}<meta property="og:site_name" content="{e(brand)}">
<meta property="og:image" content="{D}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(p.get("og_title",p["title"]))}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{D}/og.png">
<meta name="theme-color" content="{pri}"><link rel="icon" href="{icon}"><link rel="apple-touch-icon" href="/logo.png">
<script type="application/ld+json">{ld}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={font_q}:wght@400;600;800&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
<body>
<a class="skip" href="#{e(first_id)}">{e(p.get("skip_label","Bỏ qua menu"))}</a>
<nav aria-label="{e(p.get("nav_label","Menu"))}"><a class="logo" href="{rel or './'}">{e(site.get("brand_parts",[brand,""])[0])} <span>{e(site.get("brand_parts",[brand,""])[1])}</span></a>{switch}<div class="links">{nav}</div></nav>
{hero}
{body}
{footer}
{JS}
</body>
</html>
"""

def og_image(site, path_og, path_logo):
    from PIL import Image, ImageDraw, ImageFont
    th = site.get("theme", {}); pri = th.get("primary","#1d3a2c"); acc = th.get("accent","#f2b632")
    sky = [tuple(int(c[i:i+2],16) for i in (1,3,5)) for c in th.get("sky",["#f9d9a8","#b7a6d9"])[::max(1,len(th.get("sky",[1,2]))-1)]][:2]
    if len(sky) < 2: sky = [(249,217,168),(183,166,217)]
    W, H = 1200, 630; im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        k = y / H; d.line([(0,y),(W,y)], fill=tuple(int(sky[0][j]+(sky[1][j]-sky[0][j])*k) for j in range(3)))
    d.ellipse([800, 70, 1100, 370], fill="#ffe3a3")
    if site.get("hero_scene") == "sea":
        d.rectangle([0, 380, W, H], fill="#2f7fa6"); d.polygon([(0,560),(600,520),(1200,550),(1200,630),(0,630)], fill="#e9cf9c")
    else:
        d.polygon([(0,360),(300,270),(600,330),(900,280),(1200,300),(1200,630),(0,630)], fill="#8f86b8")
        d.polygon([(0,430),(350,360),(700,420),(1200,380),(1200,630),(0,630)], fill="#33543f")
        for x, h in [(40,220),(120,170),(980,230),(1080,190),(1150,150)]:
            d.polygon([(x,630-h),(x-38,600),(x+38,600)], fill="#132a1f")
        d.rectangle([0, 600, W, H], fill=pri)
    fb = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; fr = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    f1 = ImageFont.truetype(fb, 88); f2 = ImageFont.truetype(fb, 44); f3 = ImageFont.truetype(fr, 28)
    lines = site.get("og_lines", [])
    width = max([d.textlength(site["brand"], font=f1), d.textlength(site.get("og_tagline",""), font=f2)] + [d.textlength(l, font=f3) for l in lines]) + 80
    d.rounded_rectangle([60, 70, 60 + width, 170 + 130 + 50*len(lines) + 30], radius=28, fill=pri)
    d.text((100, 105), site["brand"], font=f1, fill=acc)
    d.text((100, 235), site.get("og_tagline",""), font=f2, fill="white")
    for k, l in enumerate(lines): d.text((100, 302 + 50*k), l, font=f3, fill="#d7e3db")
    im.save(path_og, optimize=True)
    lg = Image.new("RGB", (512, 512), pri); g = ImageDraw.Draw(lg)
    g.polygon([(256,70),(390,280),(330,280),(420,440),(92,440),(182,280),(122,280)], fill=acc)
    lg.save(path_logo, optimize=True)

def check(path, html_text):
    """Báo cáo SEO nhanh cho 1 trang."""
    warn = []
    t = re.search(r"<title>(.*?)</title>", html_text).group(1); t = html.unescape(t)
    dsc = html.unescape(re.search(r'name="description" content="(.*?)"', html_text).group(1))
    if len(t) > 65: warn.append(f"tiêu đề dài {len(t)} ký tự (nên ≤ 65)")
    if not 110 <= len(dsc) <= 160: warn.append(f"mô tả {len(dsc)} ký tự (nên 110–160)")
    if html_text.count("<h1") != 1: warn.append("phải có đúng 1 thẻ H1")
    ids = re.findall(r'\sid="([^"]+)"', html_text)
    dup = {i for i in ids if ids.count(i) > 1}
    if dup: warn.append(f"id bị trùng: {dup}")
    broken = set(re.findall(r'href="#([^"]+)"', html_text)) - set(ids)
    if broken: warn.append(f"link nội bộ hỏng: {broken}")
    json.loads(re.search(r'application/ld\+json">(.*?)</script>', html_text, re.S).group(1))
    print(f"  {path}: tiêu đề {len(t)} · mô tả {len(dsc)} ký tự · {'OK' if not warn else 'CẦN SỬA: ' + '; '.join(warn)}")
    return not warn

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("site"); ap.add_argument("--out"); ap.add_argument("--domain")
    a = ap.parse_args()
    site = json.load(open(a.site, encoding="utf-8"))
    if a.domain: site["domain"] = a.domain
    site.setdefault("langs", list(site["pages"].keys()))
    D = site["domain"].rstrip("/")
    out = a.out or os.path.join(os.path.dirname(os.path.abspath(a.site)), "dist")
    os.makedirs(out, exist_ok=True)
    if "hoadalat.com.vn" in D:
        # hoadalat.com.vn dùng giao diện riêng (tools/home.py) từ 12/2026: trang chủ tự lấy danh sách bài từ site/.
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import home, shutil
        n = home.home()
        shutil.copy(os.path.join(home.ROOT, "index.html"), os.path.join(out, "index.html"))
        print("hoadalat: dựng trang chủ bằng tools/home.py (%d bài) – không dùng mẫu chung." % n)
        return
    ok = True
    print("Kiểm tra SEO:")
    for c in site["langs"]:
        d = out if c == site["langs"][0] else os.path.join(out, c); os.makedirs(d, exist_ok=True)
        h = build_page(site, c); open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)
        ok &= check(lang_path(site, c), h)
    og_image(site, os.path.join(out, "og.png"), os.path.join(out, "logo.png"))
    open(os.path.join(out, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {D}/sitemap.xml\n")
    xdef = site.get("x_default", site["langs"][0])
    alts = "".join(f'<xhtml:link rel="alternate" hreflang="{c}" href="{D}{lang_path(site,c)}"/>' for c in site["langs"]) + \
           f'<xhtml:link rel="alternate" hreflang="x-default" href="{D}{lang_path(site,xdef)}"/>'
    urls = "".join(f'  <url><loc>{D}{lang_path(site,c)}</loc><lastmod>{TODAY}</lastmod>{alts}</url>\n' for c in site["langs"])
    open(os.path.join(out, "sitemap.xml"), "w", encoding="utf-8").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
    open(os.path.join(out, "_headers"), "w").write(
        "/*\n  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: SAMEORIGIN\n"
        "  Permissions-Policy: camera=(), microphone=(), geolocation=()\n/*.png\n  Cache-Control: public, max-age=2592000\n")
    open(os.path.join(out, "_redirects"), "w").write("/index.html / 301\n" + "".join(f"/{c}/index.html /{c}/ 301\n" for c in site["langs"][1:]))
    n = site.get("notfound", {})
    th = site.get("theme", {})
    open(os.path.join(out, "404.html"), "w", encoding="utf-8").write(f"""<!DOCTYPE html>
<html lang="{site['langs'][0]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>404 | {e(site['brand'])}</title><meta name="robots" content="noindex">
<style>body{{margin:0;min-height:100vh;display:grid;place-items:center;background:{th.get('primary','#1d3a2c')};color:#fff;font:17px/1.6 system-ui,sans-serif;text-align:center;padding:24px}}
h1{{font-size:44px;margin:0 0 8px;color:{th.get('accent','#f2b632')}}}a{{display:inline-block;margin:8px;padding:12px 22px;border-radius:999px;background:{th.get('accent','#f2b632')};color:#1d1a10;text-decoration:none;font-weight:600}}</style></head>
<body><main><h1>404</h1><p>{e(n.get('text','Không tìm thấy trang này.'))}</p>{''.join(f'<a href="{lang_path(site,c)}">{e(site["pages"][c].get("home_label","Trang chủ"))}</a>' for c in site['langs'])}</main></body></html>
""")
    print(("✅ Xong: " if ok else "⚠️  Xong nhưng có mục cần sửa: ") + out)

if __name__ == "__main__":
    main()
