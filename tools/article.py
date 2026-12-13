"""Dựng trang bài viết cho hoadalat.com.vn, dùng chung CSS/nav/footer với trang chủ.

Dùng:  from article import build_article, refresh_sitemap
       build_article(dict(...))   # ghi site/<slug>/index.html
       refresh_sitemap()          # gộp trang chủ + mọi bài vào site/sitemap.xml
"""
import html, json, os, re, datetime, glob

ROOT = os.path.join(os.path.dirname(__file__), '..', 'site')
D = 'https://hoadalat.com.vn'
e = html.escape

ART_CSS = '''
/* article */
.art{max-width:760px;margin:0 auto;padding:28px 20px 56px}
.art .crumb{font-size:.9rem;opacity:.8;margin:0 0 10px}.art .crumb a{color:inherit}
.art h1{font-size:clamp(1.7rem,4.5vw,2.4rem);line-height:1.2;margin:.2em 0 .4em}
.art .meta{font-size:.9rem;opacity:.75;margin-bottom:18px}
.art .lede{font-size:1.12rem;line-height:1.65}
.art h2{margin-top:2em;font-size:1.45rem}.art h3{margin-top:1.4em;font-size:1.15rem}
.art p,.art li{line-height:1.7}.art li{margin:.3em 0}
.art .toc{background:var(--soft,#f7e6ec);border-radius:14px;padding:14px 18px;margin:20px 0}
.art .toc b{display:block;margin-bottom:6px}.art .toc a,.art .src a,.art .more a,.art td a{color:#5b1f3a}
@media (prefers-color-scheme:dark){.art .toc{background:#2e1622}.art .toc a,.art .src a,.art .more a{color:#f2a03d}}.art .toc ol{margin:0;padding-left:20px}
.art table{width:100%;border-collapse:collapse;margin:14px 0;font-size:.95rem}
.art th,.art td{border:1px solid rgba(0,0,0,.12);padding:8px 10px;text-align:left;vertical-align:top}
.art th{background:rgba(91,31,58,.08)}
.art .note{background:#fff7e8;border-left:4px solid #f2a03d;padding:10px 14px;border-radius:8px}
.art details{border:1px solid rgba(0,0,0,.12);border-radius:10px;padding:10px 14px;margin:8px 0}
.art summary{font-weight:600;cursor:pointer}
.art .src{font-size:.9rem}.art .more{margin-top:28px}
@media (prefers-color-scheme:dark){.art .note{background:#2e2414}.art th{background:rgba(242,160,61,.12)}.art th,.art td,.art details{border-color:rgba(255,255,255,.15)}}
'''


def _home():
    return open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()


def build_article(a):
    """a: slug, title, desc, h1, lede, date, modified, sections[(id, h2, html)], faq[(q,a)],
    sources[(label,url)], related[(label,href)]"""
    home = _home()
    style = re.search(r'<style>.*?</style>', home, re.S).group(0).replace('</style>', ART_CSS + '</style>')
    icon = re.search(r'<link rel="icon"[^>]*>', home).group(0)
    footer = re.search(r'<footer>.*?</footer>', home, re.S).group(0)
    footer = re.sub(r'href="#', 'href="/#', footer)
    url = '%s/%s/' % (D, a['slug'])
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (i, e(h)) for i, h, _ in a['sections'])
    body = ''.join('<h2 id="%s">%s</h2>%s' % (i, e(h), c) for i, h, c in a['sections'])
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(x)) for q, x in a['faq'])
    src = ''.join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (e(u), e(l)) for l, u in a['sources'])
    rel = ''.join('<li><a href="%s">%s</a></li>' % (e(h), e(l)) for l, h in a.get('related', []))
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": a['h1'], "description": a['desc'],
         "inLanguage": "vi", "datePublished": a['date'], "dateModified": a.get('modified', a['date']),
         "image": D + "/og.png", "mainEntityOfPage": url,
         "author": {"@type": "Organization", "name": "hoadalat.com.vn", "url": D + "/"},
         "publisher": {"@id": D + "/#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": D + "/"},
            {"@type": "ListItem", "position": 2, "name": a['h1'], "item": url}]},
        {"@type": "FAQPage", "inLanguage": "vi", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a['faq']]}]}
    out = f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(a['title'])}</title>
<meta name="description" content="{e(a['desc'])}">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:url" content="{url}">
<meta property="og:title" content="{e(a['h1'])}"><meta property="og:description" content="{e(a['desc'])}">
<meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="hoadalat.com.vn">
<meta property="og:image" content="{D}/og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="article:published_time" content="{a['date']}"><meta property="article:modified_time" content="{a.get('modified', a['date'])}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{D}/og.png">
<meta name="theme-color" content="#5b1f3a">{icon}<link rel="apple-touch-icon" href="/logo.png">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
{style}
</head>
<body>
<a class="skip" href="#noi-dung">Bỏ qua menu</a>
<nav aria-label="Điều hướng chính"><a class="logo" href="/">hoadalat <span>.com.vn</span></a><div class="links"><a href="/#loai-hoa">Các loại hoa</a><a href="/#lang-hoa">Làng hoa</a><a href="/#mua-hoa">Mùa hoa</a><a href="/#mua-o-dau">Mua ở đâu</a><a href="/#bai-viet">Bài viết</a></div></nav>
<main class="art" id="noi-dung">
<p class="crumb"><a href="/">Trang chủ</a> › Bài viết</p>
<h1>{e(a['h1'])}</h1>
<p class="meta">Cập nhật {datetime.date.fromisoformat(a.get('modified', a['date'])).strftime('%d/%m/%Y')} · hoadalat.com.vn</p>
<p class="lede">{a['lede']}</p>
<div class="toc" role="navigation" aria-label="Mục lục"><b>Mục lục</b><ol>{toc}<li><a href="#hoi-dap">Hỏi đáp</a></li></ol></div>
{body}
<h2 id="hoi-dap">Hỏi đáp</h2>{faq}
<h2 id="nguon">Nguồn tham khảo</h2><ul class="src">{src}</ul>
{('<div class="more"><b>Đọc thêm</b><ul>' + rel + '</ul></div>') if rel else ''}
</main>
{footer}
</body>
</html>
'''
    d = os.path.join(ROOT, a['slug'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(out)
    assert out.count('<h1') == 1
    return url


def refresh_sitemap():
    today = datetime.date.today().isoformat()
    urls = [(D + '/', today)]
    for p in sorted(glob.glob(os.path.join(ROOT, '*', 'index.html'))):
        slug = os.path.basename(os.path.dirname(p))
        s = open(p, encoding='utf-8').read()
        m = re.search(r'article:modified_time" content="([0-9-]+)', s)
        urls.append(('%s/%s/' % (D, slug), m.group(1) if m else today))
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        ''.join('  <url><loc>%s</loc><lastmod>%s</lastmod></url>\n' % u for u in urls) + '</urlset>\n'
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(xml)
    return len(urls)


def check_links():
    bad = []
    for p in glob.glob(os.path.join(ROOT, '**', 'index.html'), recursive=True):
        s = open(p, encoding='utf-8').read()
        for h in re.findall(r'href="(/[^"#?]*)', s):
            if h.endswith(('.png', '.xml', '.txt')):
                continue
            t = os.path.join(ROOT, h.strip('/'), 'index.html') if not h.endswith('.html') else os.path.join(ROOT, h.strip('/'))
            if h != '/' and not os.path.exists(t):
                bad.append((os.path.relpath(p, ROOT), h))
        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            json.loads(blk)
    return bad
