#!/usr/bin/env python3
"""Giao diện hoadalat.com.vn (bản 12/2026): CSS chung, đầu trang, chân trang, trang chủ, trang 404.

Chạy:  python3 tools/home.py      -> ghi site/index.html và site/404.html
article.py dùng CSS, header(), footer() từ đây để mọi trang cùng một giao diện.
"""
import html, json, os, re, glob, sys
sys.path.insert(0, os.path.dirname(__file__))
from flora import flower
from catalog import C, G, fig

e = html.escape
ROOT = os.path.join(os.path.dirname(__file__), '..', 'site')
D = 'https://hoadalat.com.vn'

FONTS = ''.join(
    "@font-face{font-family:'%s';font-style:%s;font-weight:%s;font-display:swap;src:url(/fonts/%s-%s-%s-%s.woff2) format('woff2');unicode-range:%s}"
    % (fam, st, w, file, sub, w, st, rng)
    for fam, file, variants in [('Playfair Display', 'playfair-display', [('600', 'normal'), ('700', 'normal'), ('500', 'italic')]),
                                ('Be Vietnam Pro', 'be-vietnam-pro', [('400', 'normal'), ('500', 'normal'), ('600', 'normal')])]
    for w, st in variants
    for sub, rng in [('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'),
                     ('vietnamese', 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB')])

CSS = FONTS + '''
:root{--bg:#eef2ec;--paper:#fafbf8;--ink:#163828;--muted:#4e6357;--accent:#a8336a;--sun:#e2b340;--line:#cdd8cf;--soft:#e2eae3;
--serif:'Playfair Display',Georgia,'Times New Roman',serif;--sans:'Be Vietnam Pro',system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:400 17px/1.65 var(--sans);-webkit-font-smoothing:antialiased}
img,svg{max-width:100%}a{color:var(--accent);text-underline-offset:3px}a:hover{color:var(--ink)}
:focus-visible{outline:3px solid var(--sun);outline-offset:2px;border-radius:4px}
.skip{position:absolute;left:-999px;top:8px;background:var(--ink);color:#fff;padding:8px 14px;border-radius:6px;z-index:20}.skip:focus{left:8px}
.wrap{max-width:1180px;margin:0 auto;padding:0 24px}
h1,h2,h3{text-wrap:balance;font-family:var(--serif);font-weight:700;line-height:1.15;color:var(--ink);letter-spacing:-.01em}
h2{font-size:clamp(1.7rem,3.4vw,2.35rem);margin:0 0 .35em}
h3{font-size:1.2rem;font-weight:600}
.latin{font-family:var(--serif);font-style:italic;font-weight:500;color:var(--muted)}
/* đầu trang */
.top{background:var(--paper);border-bottom:1px solid var(--line);position:sticky;top:0;z-index:10}
.top .wrap{display:flex;align-items:center;gap:24px;min-height:64px}
.brand{display:flex;align-items:center;gap:8px;text-decoration:none;color:var(--ink);font:700 1.35rem/1 var(--serif);white-space:nowrap}
.brand svg{width:26px;height:30px}.brand small{font:500 .8rem var(--sans);color:var(--muted);margin-left:1px}
.menu{display:flex;gap:4px;margin-left:auto;flex-wrap:wrap}
.menu a{color:var(--ink);text-decoration:none;font-size:.95rem;padding:8px 12px;border-radius:999px}
.menu a:hover{background:var(--soft)}
.navtoggle{display:none}
@media (max-width:860px){.menu{display:none;position:absolute;left:0;right:0;top:64px;background:var(--paper);border-bottom:1px solid var(--line);flex-direction:column;padding:8px 16px 16px}
.menu.open{display:flex}.navtoggle{display:block;margin-left:auto;background:none;border:1px solid var(--line);border-radius:999px;padding:8px 14px;font:500 .95rem var(--sans);color:var(--ink)}}
/* phần chung */
section{padding:72px 0}
.lead{color:var(--muted);max-width:62ch;margin:0 0 28px;font-size:1.05rem}
.secthead{display:flex;justify-content:space-between;align-items:end;gap:20px;flex-wrap:wrap;margin-bottom:8px}
.secthead a{font-weight:500;white-space:nowrap}
.chip{display:inline-block;border:1px solid var(--line);background:var(--paper);color:var(--ink);text-decoration:none;border-radius:999px;padding:5px 12px;font-size:.9rem;margin:0 6px 8px 0}
a.chip:hover{border-color:var(--accent);color:var(--accent)}
/* hero */
.hero{padding:56px 0 64px}
.hero .wrap{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:48px;align-items:center}
.hero h1{font-size:clamp(2.3rem,5vw,3.6rem);margin:0 0 18px}
.hero p.intro{font-size:1.12rem;color:var(--muted);max-width:44ch;margin:0 0 26px}
.search{position:relative;max-width:460px}
.search input{width:100%;font:400 1rem var(--sans);padding:14px 18px 14px 46px;border:1.5px solid var(--ink);border-radius:999px;background:var(--paper);color:var(--ink)}
.search svg{position:absolute;left:16px;top:15px;width:20px;height:20px}
.results{list-style:none;margin:6px 0 0;padding:6px;background:var(--paper);border:1px solid var(--line);border-radius:14px;position:absolute;left:0;right:0;z-index:5;box-shadow:0 12px 30px rgba(22,56,40,.12)}
.results:empty{display:none}.results a{display:block;padding:8px 12px;border-radius:8px;color:var(--ink);text-decoration:none}.results a:hover,.results a.on{background:var(--soft)}
.quick{margin-top:16px}
.wall{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.spec{display:block;background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:10px 10px 12px;text-decoration:none;color:var(--ink);position:relative}
.spec svg{display:block;width:100%;height:auto;aspect-ratio:120/140}
.spec b{display:block;font:600 .95rem var(--sans);margin-top:6px;border-top:1px dashed var(--line);padding-top:6px}
.spec i{display:block;font:italic 500 .82rem var(--serif);color:var(--muted)}
.spec:hover{border-color:var(--accent)}.spec:hover b{color:var(--accent)}
@media (max-width:960px){.hero .wrap{grid-template-columns:1fr}.wall{grid-template-columns:repeat(4,minmax(120px,1fr));overflow-x:auto;padding-bottom:6px}}
@media (max-width:560px){.wall{grid-template-columns:repeat(12,120px)}}
/* đang vào mùa */
.season{background:var(--ink);color:#e9efe9;padding:0}
.season .wrap{display:grid;grid-template-columns:repeat(3,1fr)}
.season a{color:#fff;text-decoration:none;padding:22px 24px;border-left:1px solid rgba(255,255,255,.16);display:block}
.season a:first-child{border-left:0;padding-left:0}
.season b{display:block;font:600 1.15rem var(--serif);color:#fff}.season span{font-size:.92rem;color:#bfd0c4}
.season a:hover b{color:var(--sun)}
@media (max-width:760px){.season .wrap{grid-template-columns:1fr}.season a{border-left:0;border-top:1px solid rgba(255,255,255,.16);padding-left:0}.season a:first-child{border-top:0}}
/* theo dịp */
.occ{border-top:1.5px solid var(--ink)}
.occ>div{display:grid;grid-template-columns:220px 1fr 280px;gap:24px;padding:18px 0;border-bottom:1px solid var(--line);align-items:start}
.occ h3{margin:2px 0 0;font-size:1.2rem}.occ p{margin:0;color:var(--muted);font-size:.95rem}
@media (max-width:860px){.occ>div{grid-template-columns:1fr;gap:6px}}
/* cắm hoa */
.ikebana{background:var(--paper);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.rules{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 40px;margin:8px 0 28px}
.rules>div{display:grid;grid-template-columns:64px 1fr;gap:14px;align-items:start}
.rules svg{width:64px;height:64px;background:var(--bg);border-radius:50%}
.rules h3{margin:4px 0 2px;font-size:1.08rem}.rules p{margin:0;color:var(--muted);font-size:.94rem}
@media (max-width:860px){.rules{grid-template-columns:1fr}}
/* thư viện */
.tabs{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 22px}
.tabs button{font:500 .92rem var(--sans);border:1px solid var(--line);background:var(--paper);color:var(--ink);border-radius:999px;padding:7px 14px;cursor:pointer}
.tabs button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.lib{display:grid;grid-template-columns:repeat(3,1fr);gap:0 36px;border-top:1.5px solid var(--ink)}
.item{display:grid;grid-template-columns:74px 1fr;gap:16px;padding:18px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink)}
.item .th{background:var(--paper);border:1px solid var(--line);border-radius:6px;padding:4px;height:86px}
.item .th svg{width:100%;height:100%}
.item h3{margin:0 0 4px;font-size:1.05rem;line-height:1.3}
.item p{margin:0;color:var(--muted);font-size:.9rem;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.item:hover h3{color:var(--accent)}
.item[hidden]{display:none}
.item time{font-size:.82rem;color:var(--muted)}
.newtop{margin:16px 0 0;font-size:.98rem}.newtop b{background:var(--accent);color:#fff;font-weight:600;font-size:.82rem;border-radius:999px;padding:4px 10px;margin-right:6px}
@media (max-width:960px){.lib{grid-template-columns:repeat(2,1fr)}}@media (max-width:620px){.lib{grid-template-columns:1fr}}
/* lịch */
.months{display:grid;grid-template-columns:repeat(12,minmax(92px,1fr));overflow-x:auto;border-top:1.5px solid var(--ink)}
.months div{padding:12px 10px 16px;border-right:1px solid var(--line);font-size:.86rem;color:var(--muted)}
.months div:last-child{border-right:0}
.months b{display:block;font:600 1rem var(--serif);color:var(--ink);margin-bottom:6px}
.months div.now{background:var(--paper);box-shadow:inset 0 3px 0 var(--accent)}
.months span{display:block;margin-bottom:4px}
/* làng hoa + mua */
.two{display:grid;grid-template-columns:1fr 1fr;gap:56px}
.two dl{margin:0;border-top:1.5px solid var(--ink)}
.two dt{font:600 1.08rem var(--serif);padding-top:14px}.two dd{margin:2px 0 0;padding-bottom:14px;border-bottom:1px solid var(--line);color:var(--muted);font-size:.95rem}
@media (max-width:860px){.two{grid-template-columns:1fr;gap:36px}}
.facts{display:flex;flex-wrap:wrap;gap:12px 40px;color:var(--muted);font-size:.95rem;margin-top:36px}
.facts b{color:var(--ink);font:700 1.25rem var(--serif);margin-right:6px}
/* hỏi đáp */
details{border-bottom:1px solid var(--line);padding:14px 0}details:first-of-type{border-top:1.5px solid var(--ink)}
summary{cursor:pointer;font:600 1.05rem var(--sans);list-style:none;display:flex;justify-content:space-between;gap:16px}
summary::-webkit-details-marker{display:none}summary:after{content:'+';font:400 1.4rem/1 var(--sans);color:var(--accent)}
details[open] summary:after{content:'−'}details p{margin:10px 0 0;color:var(--muted);max-width:70ch}
/* chân trang */
footer{background:var(--ink);color:#c9d6cc;padding:56px 0 28px;font-size:.92rem}
footer a{color:#e9efe9;text-decoration:none}footer a:hover{color:var(--sun)}
.fgrid{display:grid;grid-template-columns:1.3fr 1.6fr 1.1fr 1fr 1fr;gap:32px}
footer h2{font:600 1rem var(--sans);color:#fff;margin:0 0 10px}
footer ul{list-style:none;margin:0;padding:0}footer li{margin:5px 0}
.fbrand{font:700 1.4rem var(--serif);color:#fff}
.social{display:flex;flex-wrap:wrap;gap:8px;margin:16px 0 0;padding:0}.social li{margin:0}
.social a{display:inline-flex;align-items:center;gap:8px;border:1px solid rgba(255,255,255,.22);border-radius:999px;padding:6px 14px 6px 8px}
.social a:hover{border-color:var(--sun)}.social svg{width:22px;height:22px;flex:none}
.legal{border-top:1px solid rgba(255,255,255,.14);margin-top:36px;padding-top:18px;color:#9fb3a6}
@media (max-width:860px){.fgrid{grid-template-columns:1fr 1fr}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

LOGO = flower('rose', '#a8336a', '#6d1d42')


def header(prefix=''):
    links = [('Loài hoa', '#thu-vien'), ('Theo dịp', '#theo-dip'), ('Cắm & chăm hoa', '#cam-hoa'),
             ('Mùa hoa', '#lich'), ('Mua hoa', '#mua-hoa')]
    return ('<a class="skip" href="#noi-dung">Bỏ qua menu</a><header class="top"><div class="wrap">'
            '<a class="brand" href="/" aria-label="hoadalat.com.vn – trang chủ">%s<span>hoa đà lạt<small>.com.vn</small></span></a>'
            '<button class="navtoggle" type="button" aria-expanded="false" aria-controls="menu">Danh mục</button>'
            '<nav class="menu" id="menu" aria-label="Điều hướng chính">%s</nav></div></header>'
            % (LOGO, ''.join('<a href="%s%s">%s</a>' % (prefix, h, t) for t, h in links)))


NAVJS = ("<script>(function(){var b=document.querySelector('.navtoggle'),m=document.getElementById('menu');if(b)b.onclick=function(){"
         "var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)};})();</script>")


def articles():
    """Đọc mọi bài đã đăng: slug -> (h1, desc)."""
    out = {}
    for p in sorted(glob.glob(os.path.join(ROOT, '*', 'index.html'))):
        slug = os.path.basename(os.path.dirname(p))
        s = open(p, encoding='utf-8').read()
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
        d = re.search(r'<meta name="description" content="(.*?)"', s)
        if h1 and slug not in C and slug not in ('fonts',):
            name = html.unescape(re.sub('<[^>]+>', '', h1.group(1))).split(':')[0].replace(' Đà Lạt', '').replace(' Lâm Đồng', '')
            C[slug] = (name, '', 'bouquet', '#a8336a', '#e2b340', 'hoa' if name.lower().startswith(('hoa ', 'lan ')) else 'cam-nang')
        if h1:
            out[slug] = (html.unescape(re.sub('<[^>]+>', '', h1.group(1))), html.unescape(d.group(1)) if d else '')
    return out


SOCIAL = [
    ('Facebook', 'https://www.facebook.com/hoadalat.com.vn',
     '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#e9efe9"/><path d="M13.2 19v-6h2l.3-2.4h-2.3V9.2c0-.7.2-1.2 1.2-1.2h1.2V5.9c-.2 0-1-.1-1.8-.1-1.8 0-3 1.1-3 3.1v1.8h-2V13h2v6z" fill="#163828"/></svg>'),
    ('TikTok', 'https://www.tiktok.com/@hoadalat.com.vn',
     '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#e9efe9"/><path d="M13.6 5.5h2c.2 1.5 1.1 2.5 2.6 2.7v2a5 5 0 0 1-2.6-.8v4.5a3.9 3.9 0 1 1-3.9-3.9h.4v2.1h-.4a1.8 1.8 0 1 0 1.9 1.8z" fill="#163828"/></svg>'),
    ('Pinterest', 'https://www.pinterest.com/hoadalatcomvn/',
     '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#e9efe9"/><path d="M12.4 5.6c-3.6 0-5.4 2.6-5.4 4.7 0 1.3.5 2.4 1.5 2.8.2.1.3 0 .4-.2l.1-.6c0-.2 0-.3-.1-.4-.3-.4-.5-.9-.5-1.6 0-2.1 1.5-3.9 4-3.9 2.2 0 3.4 1.3 3.4 3.1 0 2.4-1 4.3-2.6 4.3-.9 0-1.5-.7-1.3-1.6.2-1 .7-2.2.7-2.9 0-.7-.4-1.2-1.1-1.2-.9 0-1.6.9-1.6 2.2 0 .8.3 1.3.3 1.3l-1.1 4.5c-.3 1.3 0 3-.1 3.1.1.1.2 0 .3-.1.1-.2 1-1.4 1.3-2.6l.5-2c.3.5 1 .9 1.8.9 2.4 0 4-2.2 4-5.1 0-2.2-1.9-4.3-4.6-4.3z" fill="#163828"/></svg>'),
]


def social_html():
    return '<ul class="social" aria-label="Kênh của hoadalat.com.vn">%s</ul>' % ''.join(
        '<li><a href="%s" target="_blank" rel="noopener">%s%s</a></li>' % (u, ic, n) for n, u, ic in SOCIAL)


def footer():
    arts = articles()
    cols = ''
    for g in ['hoa', 'lan', 'chau', 'cam-nang', 'mua']:
        if g in ('lan',):
            continue
        items = [s for s in C if C[s][5] == g or (g == 'chau' and C[s][5] == 'lan')]
        if g == 'hoa':
            continue
        cols += '<div><h2>%s</h2><ul>%s</ul></div>' % (e(G[g] if g != 'chau' else 'Lan, hoa chậu & hoa khô'), ''.join(
            '<li><a href="/%s/">%s</a></li>' % (s, e(C[s][0])) for s in items if s in arts))
    flowers = ''.join('<li><a href="/%s/">%s</a></li>' % (s, e(C[s][0])) for s in C if C[s][5] == 'hoa' and s in arts)
    return ('<footer><div class="wrap"><div class="fgrid"><div><div class="fbrand">hoa đà lạt</div>'
            '<p>Cẩm nang độc lập về hoa Đà Lạt – Lâm Đồng: chọn hoa, chăm hoa, cắm hoa và mua hoa. Trang không bán hàng; số liệu dẫn từ báo chí và cơ quan chuyên ngành, có ghi nguồn trong từng bài.</p>' + social_html() + '</div>'
            '<div><h2>Hoa cắt cành</h2><ul style="columns:2;column-gap:16px">%s</ul></div>%s</div>'
            '<p class="legal">© 2026 hoadalat.com.vn · Nội dung tổng hợp và biên soạn lại từ nhiều nguồn, ghi rõ trong mỗi bài.</p></div></footer>'
            % (flowers, cols))


SEARCH_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="#163828" stroke-width="2"/><path d="M15.5 15.5L21 21" stroke="#163828" stroke-width="2" stroke-linecap="round"/></svg>'


def rule_svg(kind):
    """Sơ đồ nhỏ minh họa 6 nguyên tắc cắm hoa."""
    a, b, l = '#a8336a', '#e2b340', '#3f6b4f'
    c = lambda x, y, r, col: '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, col)
    ln = lambda x1, y1, x2, y2: '<path d="M%s %s L%s %s" stroke="%s" stroke-width="1.6"/>' % (x1, y1, x2, y2, l)
    d = {
        'caothap': ln(32, 52, 20, 18) + ln(32, 52, 34, 12) + ln(32, 52, 46, 26) + c(20, 18, 5, a) + c(34, 12, 5, b) + c(46, 26, 5, a),
        'thuaday': ''.join(c(x, y, 3.5, a) for x, y in [(18, 20), (22, 26), (16, 30), (24, 18), (20, 34)]) + c(44, 22, 4, b) + c(46, 40, 4, a),
        'huthuc': c(24, 30, 10, a) + '<circle cx="42" cy="26" r="9" fill="none" stroke="%s" stroke-width="1.6" stroke-dasharray="3 3"/>' % a + c(36, 44, 4, b),
        'nguacui': ln(32, 52, 22, 16) + ln(32, 52, 48, 40) + c(22, 16, 5, a) + c(48, 40, 5, b) + '<path d="M26 14 Q40 6 46 18" stroke="%s" fill="none" stroke-dasharray="2 3"/>' % l,
        'nhenang': c(32, 16, 4, b) + c(24, 22, 3.5, b) + c(40, 22, 3.5, b) + c(32, 42, 11, a),
        'tantu': ln(32, 52, 14, 14) + ln(32, 52, 32, 10) + ln(32, 52, 50, 14) + c(14, 14, 4, a) + c(32, 10, 4, b) + c(50, 14, 4, a) + c(32, 50, 3, l),
    }[kind]
    return '<svg viewBox="0 0 64 64" aria-hidden="true">%s</svg>' % d


OCCASIONS = [
    ('Tết Nguyên đán', 'Mua hoa cắt cành khoảng 25–28 tháng Chạp; lan chậu mua sớm hơn.', ['hoa-lay-on-da-lat', 'hoa-cuc-da-lat', 'lan-ho-diep-da-lat', 'dia-lan-da-lat', 'hoa-cat-tuong-da-lat', 'hoa-dong-tien-da-lat'], ('Cắm bình hoa Tết', '/cach-cam-binh-hoa-tet/')),
    ('Cưới hỏi', 'Tông trắng, kem, hồng phấn; làm hoa sát ngày vì cánh mỏng dễ dập.', ['hoa-baby-da-lat', 'hoa-cat-tuong-da-lat', 'hoa-hong-da-lat', 'hoa-rum-da-lat', 'hoa-mao-luong-da-lat'], None),
    ('Tặng mẹ, 8/3, 20/10', 'Cẩm chướng hồng gắn với lòng biết ơn mẹ; đặt trước vài ngày vì giá tăng sát lễ.', ['hoa-cam-chuong-da-lat', 'hoa-hong-da-lat', 'hoa-cat-tuong-da-lat', 'hoa-thach-thao-da-lat'], None),
    ('Tặng thầy cô 20/11', 'Màu tươi, bó gọn, ít phấn.', ['hoa-cam-chuong-da-lat', 'hoa-huong-duong-da-lat', 'hoa-dien-vi-da-lat', 'hoa-dong-tien-da-lat'], None),
    ('Khai trương', 'Hoa bền, màu đỏ – vàng; kệ hoa cần hoa chịu nắng gió.', ['hoa-dong-tien-da-lat', 'hoa-hong-mon-da-lat', 'hoa-huong-duong-da-lat', 'lan-ho-diep-da-lat'], None),
    ('Tốt nghiệp', 'Bó hoa phải tươi qua nhiều giờ ngoài trời: quấn gốc giữ nước.', ['hoa-huong-duong-da-lat', 'hoa-baby-da-lat', 'hoa-dong-tien-da-lat'], None),
    ('Bàn thờ, ngày rằm', 'Hoa tươi, ít phấn; tỉa nhị lily trước khi chưng.', ['hoa-cuc-da-lat', 'hoa-lay-on-da-lat', 'hoa-lily-da-lat'], None),
    ('Quà mang về từ Đà Lạt', 'Nhẹ, bền, không cần nước.', ['hoa-bat-tu-da-lat', 'hoa-salem-da-lat', 'sen-da-da-lat', 'hoa-lavender-da-lat'], ('Gửi hoa đi xa', '/gui-hoa-da-lat-di-xa/')),
]

RULES = [
    ('caothap', 'Cao thấp so le', 'Cành dài – ngắn khác nhau, tránh để các bông nằm cùng một độ cao.'),
    ('thuaday', 'Thưa dày có chừng', 'Có chỗ cụm hoa dày, có chỗ để thoáng cho bình “thở”.'),
    ('huthuc', 'Đặc rỗng xen nhau', 'Bông to, đậm màu làm điểm nhấn; hoa nhỏ, lá và khoảng trống làm nền.'),
    ('nguacui', 'Ngửa cúi hô ứng', 'Có bông ngẩng lên, có bông nghiêng xuống, như đang nhìn nhau.'),
    ('nhenang', 'Trên nhẹ dưới nặng', 'Hoa nhỏ, màu nhạt ở trên; hoa to, màu đậm gần miệng bình.'),
    ('tantu', 'Trên tỏa dưới tụ', 'Phía trên xòe rộng, các cành gom lại một điểm ở miệng bình.'),
]

MONTHS = [('Tháng 1', ['Cao điểm hoa Tết', 'Mai anh đào']), ('Tháng 2', ['Tết Nguyên đán', 'Valentine 14/2']),
          ('Tháng 3', ['8/3', 'Phượng tím']), ('Tháng 4', ['Mùa cưới', 'Hoa đẹp, ít dập']),
          ('Tháng 5', ['Tốt nghiệp', 'Mimosa']), ('Tháng 6', ['Mùa mưa bắt đầu', 'Đóng gói kỹ']),
          ('Tháng 7', ['Oải hương', 'Hoa dễ dập']), ('Tháng 8', ['Mùa mưa']),
          ('Tháng 9', ['Xuống giống vụ Tết']), ('Tháng 10', ['20/10', 'Dã quỳ chớm nở']),
          ('Tháng 11', ['20/11', 'Dã quỳ']), ('Tháng 12', ['Giáng sinh', 'Festival Hoa (năm chẵn)', 'Đặt hoa Tết'])]

FAQ = [
    ('Hoa Đà Lạt có những loại nào nổi tiếng?', 'Các loại chủ lực là cúc, hồng, lily, lay ơn, cẩm chướng, đồng tiền, cát tường và hoa chậu như lan hồ điệp, địa lan. Lâm Đồng có hơn 400 loài và hàng nghìn giống hoa.'),
    ('Mùa nào hoa Đà Lạt đẹp nhất?', 'Hoa trồng nhà kính có quanh năm. Vụ lớn nhất là vụ Tết; mùa khô (khoảng tháng 12 – 4) hoa đẹp, ít dập hơn mùa mưa.'),
    ('Mua hoa Đà Lạt ở đâu?', 'Tại Đà Lạt: khu bán hoa ở chợ Đà Lạt, chợ hoa Tết, phiên chợ Rau – Hoa mùa Festival, các làng hoa. Mua số lượng lớn thì lấy từ vựa, gửi xe đi tỉnh.'),
    ('Làm sao giữ hoa tươi lâu?', 'Chọn hoa vừa hé, cắt xiên gốc, tỉa lá dưới nước, thay nước 1–2 ngày một lần, để nơi mát và xa trái cây chín.'),
]


def head(title, desc, url, ogtype='website', extra='', image=None, robots='index,follow,max-image-preview:large'):
    image = image or D + '/og.png'
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="{robots}">
<meta name="p:domain_verify" content="5766842db86e95fd2675dc15b19163c9">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="hoadalat.com.vn">
<meta property="og:image" content="{image}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{image}">
<meta name="theme-color" content="#163828"><link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/logo.png" type="image/png" sizes="512x512"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">
<link rel="alternate" type="application/rss+xml" title="hoadalat.com.vn" href="/feed.xml">
<link rel="preload" href="/fonts/playfair-display-vietnamese-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/be-vietnam-pro-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>{extra}'''


def newest(arts, n=6):
    """n bài mới nhất [(ngày, slug)] theo article:published_time – dùng cho mục "Bài mới" đầu trang chủ."""
    items = []
    for s in arts:
        p = open(os.path.join(ROOT, s, 'index.html'), encoding='utf-8').read()
        m = re.search(r'article:published_time" content="([0-9-]+)', p)
        if m and s in C:
            items.append((m.group(1), s))
    return sorted(items, reverse=True)[:n]


def feed(arts):
    """site/feed.xml – RSS 20 bài mới nhất (ngày đăng lấy từ article:published_time), ảnh ghim dọc nếu có."""
    import datetime
    items = []
    for s in arts:
        p = open(os.path.join(ROOT, s, 'index.html'), encoding='utf-8').read()
        m = re.search(r'article:published_time" content="([0-9-]+)"', p)
        d = m.group(1) if m else '2026-12-13'
        items.append((d, s))
    items.sort(reverse=True)
    out = []
    for d, s in items[:20]:
        h1, desc = arts[s][0], arts[s][1]
        img = '/pin/%s.png' % s if os.path.exists(os.path.join(ROOT, 'pin', s + '.png')) else '/og/%s.png' % s
        dt = datetime.datetime.strptime(d, '%Y-%m-%d').replace(hour=7)
        out.append('<item><title>%s</title><link>%s/%s/</link><guid>%s/%s/</guid><pubDate>%s</pubDate><description>%s</description>'
                   '<enclosure url="%s%s" type="image/png" length="0"/></item>'
                   % (e(h1), D, s, D, s, dt.strftime('%a, %d %b %Y %H:%M:%S +0700'), e(desc), D, img))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>'
           '<title>Cẩm nang Hoa Đà Lạt – hoadalat.com.vn</title><link>%s/</link><language>vi</language>'
           '<description>Chọn hoa, chăm hoa, cắm hoa và mua hoa Đà Lạt.</description>'
           '<atom:link href="%s/feed.xml" rel="self" type="application/rss+xml"/>%s</channel></rss>\n' % (D, D, ''.join(out)))
    open(os.path.join(ROOT, 'feed.xml'), 'w', encoding='utf-8').write(xml)


def home():
    arts = articles()
    wall = ['hoa-hong-da-lat', 'hoa-cuc-da-lat', 'lan-ho-diep-da-lat', 'hoa-lily-da-lat', 'hoa-cam-tu-cau-da-lat', 'hoa-tulip-da-lat',
            'hoa-cat-tuong-da-lat', 'hoa-lay-on-da-lat', 'hoa-huong-duong-da-lat', 'dia-lan-da-lat', 'hoa-cam-chuong-da-lat', 'sen-da-da-lat']
    wall_html = ''.join('<a class="spec" href="/%s/">%s<b>%s</b><i>%s</i></a>' % (s, fig(s), e(C[s][0]), e(C[s][1])) for s in wall if s in arts)
    quick = [('Hoa Tết 2027', '/hoa-tet-da-lat-2027/'), ('Lan hồ điệp', '/lan-ho-diep-da-lat/'), ('Cắm bình hoa Tết', '/cach-cam-binh-hoa-tet/'),
             ('Gửi hoa đi xa', '/gui-hoa-da-lat-di-xa/'), ('Mua hoa sỉ', '/mua-hoa-da-lat-si/')]
    occ = ''
    for name, note, slugs, extra in OCCASIONS:
        chips = ''.join('<a class="chip" href="/%s/">%s</a>' % (s, e(C[s][0])) for s in slugs if s in arts)
        if extra:
            chips += '<a class="chip" href="%s" style="border-color:var(--ink)">%s</a>' % (extra[1], e(extra[0]))
        occ += '<div><h3>%s</h3><div>%s</div><p>%s</p></div>' % (e(name), chips, e(note))
    rules = ''.join('<div>%s<div><h3>%s</h3><p>%s</p></div></div>' % (rule_svg(k), e(t), e(x)) for k, t, x in RULES)
    new = newest(arts)
    new_html = ''.join('<a class="item" href="/%s/"><span class="th">%s</span><span><time datetime="%s">%s</time><h3>%s</h3><p>%s</p></span></a>' % (
        s, fig(s), d, '/'.join(reversed(d.split('-'))), e(arts[s][0]), e(arts[s][1])) for d, s in new)
    new_top = '<p class="newtop"><b>Bài mới</b> <a href="/%s/">%s</a></p>' % (new[0][1], e(arts[new[0][1]][0].split(':')[0])) if new else ''
    order = ['mua', 'hoa', 'lan', 'chau', 'cam-nang']
    lib = ''.join('<a class="item" href="/%s/" data-g="%s"><span class="th">%s</span><span><h3>%s</h3><p>%s</p></span></a>' % (
        s, C[s][5], fig(s), e(arts[s][0]), e(arts[s][1])) for g in order for s in C if C[s][5] == g and s in arts)
    tabs = '<button type="button" aria-pressed="true" data-g="">Tất cả (%d)</button>' % len(arts) + ''.join(
        '<button type="button" aria-pressed="false" data-g="%s">%s</button>' % (g, e(G[g])) for g in order)
    months = ''.join('<div data-m="%d"><b>%s</b>%s</div>' % (i + 1, m, ''.join('<span>%s</span>' % e(t) for t in tags)) for i, (m, tags) in enumerate(MONTHS))
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in FAQ)
    idx = json.dumps([{'t': arts[s][0], 'n': C[s][0], 'h': '/%s/' % s} for s in arts], ensure_ascii=False)
    title = 'Hoa Đà Lạt: cẩm nang chọn, chăm, cắm và mua hoa | hoadalat'
    desc = 'Cẩm nang hoa Đà Lạt: hơn 30 loài hoa từ hồng, cúc, lily đến lan hồ điệp; chọn hoa theo dịp, cách cắm, giữ hoa tươi, lịch hoa và nơi mua hoa sỉ, lẻ.'
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Organization", "@id": D + "/#org", "name": "hoadalat.com.vn", "url": D + "/", "logo": D + "/logo.png", "sameAs": [u for _, u, _ in SOCIAL]},
        {"@type": "WebSite", "@id": D + "/#website", "url": D + "/", "name": "hoadalat.com.vn", "inLanguage": "vi", "publisher": {"@id": D + "/#org"}},
        {"@type": "WebPage", "@id": D + "/#page", "url": D + "/", "name": title, "description": desc, "inLanguage": "vi", "isPartOf": {"@id": D + "/#website"}},
        {"@type": "ItemList", "name": "Bài viết về hoa Đà Lạt", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "url": "%s/%s/" % (D, s), "name": arts[s][0]} for i, s in enumerate(arts)]},
        {"@type": "FAQPage", "inLanguage": "vi", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    page = f'''<!DOCTYPE html>
<html lang="vi">
<head>
{head(title, desc, D + '/')}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
{header()}
<main id="noi-dung">
<section class="hero"><div class="wrap">
<div>
<h1>Cẩm nang hoa Đà Lạt</h1>
<p class="intro">Chọn đúng hoa, chăm cho bền và biết mua ở đâu – từng loài hoa của xứ ngàn hoa, viết dựa trên nguồn báo chí và nhà vườn Lâm Đồng.</p>
<form class="search" role="search" onsubmit="return false">{SEARCH_ICON}<label class="skip" for="q">Tìm loài hoa hoặc bài viết</label>
<input id="q" type="search" autocomplete="off" placeholder="Tìm hoa: hồng, lan hồ điệp, cắm bình…" aria-controls="kq"><ul class="results" id="kq"></ul></form>
<div class="quick">{''.join('<a class="chip" href="%s">%s</a>' % (h, e(t)) for t, h in quick)}</div>
{new_top}
</div>
<div class="wall" aria-label="Các loài hoa Đà Lạt">{wall_html}</div>
</div></section>

<section class="season" aria-label="Đang vào mùa"><div class="wrap">
<a href="/festival-hoa-da-lat-2026/"><b>Festival Hoa Đà Lạt 2026</b><span>Khai mạc tối 20/12 – các không gian hoa mở đến 3/1/2027</span></a>
<a href="/hoa-tet-da-lat-2027/"><b>Hoa Tết Bính Ngọ… Đinh Mùi 2027</b><span id="tet">Tết Nguyên đán: thứ Bảy 6/2/2027</span></a>
<a href="/cho-hoa-da-lat/"><b>Phiên chợ Rau – Hoa</b><span>24/12/2026 – 3/1/2027, quảng trường Lâm Viên</span></a>
</div></section>

<section id="bai-moi" style="padding-bottom:0"><div class="wrap">
<div class="secthead"><h2>Bài mới</h2><a href="#thu-vien">Xem tất cả bài</a></div>
<div class="lib">{new_html}</div>
</div></section>

<section id="theo-dip"><div class="wrap">
<div class="secthead"><h2>Chọn hoa theo dịp</h2></div>
<p class="lead">Gợi ý loài hoa hợp từng dịp, kèm điều cần lưu ý khi mua. Bấm vào tên hoa để xem cách chọn và chăm.</p>
<div class="occ">{occ}</div>
</div></section>

<section class="ikebana" id="cam-hoa"><div class="wrap">
<div class="secthead"><h2>Sáu nguyên tắc cắm hoa</h2><a href="/cach-cam-binh-hoa-tet/">Hướng dẫn cắm bình hoa Tết</a></div>
<p class="lead">Rút từ “sáu phép cơ bản” của nghệ thuật cắm hoa phương Đông – áp dụng được cho mọi bình hoa ở nhà, từ bình Tết đến bình bàn trà.</p>
<div class="rules">{rules}</div>
<a class="chip" href="/cach-chon-hoa-tuoi-lau/">Chọn hoa tươi lâu</a><a class="chip" href="/gui-hoa-da-lat-di-xa/">Gửi hoa đi xa</a><a class="chip" href="/hoa-bat-tu-da-lat/">Làm hoa khô</a>
</div></section>

<section id="thu-vien"><div class="wrap">
<div class="secthead"><h2>Thư viện các loài hoa</h2></div>
<p class="lead">Mỗi bài gồm cách chọn, cách chăm, những lưu ý và nguồn tham khảo.</p>
<div class="tabs" role="group" aria-label="Lọc theo nhóm">{tabs}</div>
<div class="lib">{lib}</div>
</div></section>

<section id="lich" style="padding-top:24px"><div class="wrap">
<div class="secthead"><h2>Lịch hoa trong năm</h2><a href="/lich-hoa-da-lat-theo-thang/">Xem lịch chi tiết 12 tháng</a></div>
<p class="lead">Những dịp nhu cầu hoa tăng và lưu ý mùa vụ. Thời tiết có thể làm mùa hoa lệch vài tuần.</p>
<div class="months">{months}</div>
</div></section>

<section id="mua-hoa" style="background:var(--paper);border-top:1px solid var(--line)"><div class="wrap">
<div class="two">
<div><div class="secthead"><h2>Làng hoa</h2><a href="/lang-hoa-da-lat/">Đọc thêm</a></div>
<dl><dt>Hà Đông</dt><dd>Làng hoa đầu tiên của Đà Lạt (1938); nay trồng ly, lan, hồng, cúc, baby.</dd>
<dt>Thái Phiên</dt><dd>Vùng nhà kính dày đặc; nổi tiếng cúc và hoa ly.</dd>
<dt>Vạn Thành</dt><dd>Hồng, cẩm chướng, ly, cát tường, đồng tiền, sen đá.</dd>
<dt>Hiệp Thạnh</dt><dd>“Thủ phủ lay ơn” dưới chân đèo Prenn.</dd></dl></div>
<div><div class="secthead"><h2>Mua hoa ở đâu</h2><a href="/cho-hoa-da-lat/">Đọc thêm</a></div>
<dl><dt>Chợ Đà Lạt</dt><dd>Khu bán hoa lẻ, đi sáng sớm hoa tươi nhất.</dd>
<dt>Chợ hoa Tết, phiên chợ Rau – Hoa</dt><dd>Theo mùa: cận Tết và mùa Festival Hoa.</dd>
<dt>Vựa hoa, nhà vườn</dt><dd>Mua sỉ, gửi xe đi tỉnh – xem <a href="/mua-hoa-da-lat-si/">hướng dẫn mua sỉ</a>.</dd>
<dt>Chợ hoa đầu mối TP.HCM</dt><dd>Hoa Đà Lạt về chợ hoa Đầm Sen, Hồ Thị Kỷ.</dd></dl></div>
</div>
<div class="facts"><span><b>12.610 ha</b>hoa toàn tỉnh Lâm Đồng (Báo Lâm Đồng, 12/2026)</span><span><b>Hơn 400</b>loài hoa, hàng nghìn giống</span><span><b>16 triệu</b>chậu lan hồ điệp mỗi năm (Hiệp hội Hoa Đà Lạt, 2/2026)</span></div>
</div></section>

<section id="hoi-dap"><div class="wrap" style="max-width:860px">
<h2>Hỏi đáp</h2>{faq}
</div></section>
</main>
{footer()}
{NAVJS}
<script>
(function(){{
var A={idx};
var q=document.getElementById('q'),kq=document.getElementById('kq');
function n(s){{return s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/đ/g,'d');}}
q.addEventListener('input',function(){{var v=n(q.value.trim());kq.innerHTML='';if(!v)return;
A.filter(function(a){{return n(a.t+' '+a.n).indexOf(v)>-1}}).slice(0,7).forEach(function(a){{var li=document.createElement('li');li.innerHTML='<a href="'+a.h+'"></a>';li.firstChild.textContent=a.t;kq.appendChild(li);}});
if(!kq.children.length)kq.innerHTML='<li style="padding:8px 12px;color:#4e6357">Chưa có bài cho từ này – thử tên loài hoa khác.</li>';}});
q.addEventListener('keydown',function(ev){{if(ev.key==='Enter'){{var f=kq.querySelector('a');if(f)location.href=f.getAttribute('href');}}if(ev.key==='Escape')kq.innerHTML='';}});
document.querySelectorAll('.tabs button').forEach(function(b){{b.onclick=function(){{
document.querySelectorAll('.tabs button').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}});
var g=b.dataset.g;document.querySelectorAll('.item[data-g]').forEach(function(it){{it.hidden=g&&it.dataset.g!==g}});}}}});
var m=new Date().getMonth()+1,c=document.querySelector('.months [data-m="'+m+'"]');if(c)c.className='now';
var d=Math.ceil((new Date(2027,1,6)-new Date())/864e5),t=document.getElementById('tet');if(t&&d>0)t.textContent='Còn '+d+' ngày đến Tết Nguyên đán (6/2/2027)';
}})();
</script>
</body>
</html>
'''
    page = page.replace('Hoa Tết Bính Ngọ… Đinh Mùi 2027', 'Hoa Tết 2027')
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(page)
    nf = f'''<!DOCTYPE html>
<html lang="vi"><head>{head('Không tìm thấy trang | hoadalat', 'Trang bạn tìm không có trên hoadalat.com.vn.', D + '/', robots='noindex,follow')}<style>{CSS}</style></head><body>{header('/')}
<main id="noi-dung"><section class="hero"><div class="wrap"><div><h1>Không tìm thấy trang</h1>
<p class="intro">Đường dẫn có thể đã đổi. Về trang chủ để tìm loài hoa bạn cần.</p><a class="chip" href="/">Về trang chủ</a></div>
<div>{flower('tulip', '#e0404f', '#f2a0a8')}</div></div></section></main>{footer()}{NAVJS}</body></html>'''
    open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8').write(nf)
    feed(arts)
    return len(arts)


if __name__ == '__main__':
    print('trang chủ:', home(), 'bài')
