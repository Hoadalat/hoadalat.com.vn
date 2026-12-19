"""Dựng trang bài viết cho hoadalat.com.vn, dùng chung CSS/nav/footer với trang chủ.

Dùng:  from article import build_article, refresh_sitemap
       build_article(dict(...))   # ghi site/<slug>/index.html
       refresh_sitemap()          # gộp trang chủ + mọi bài vào site/sitemap.xml
"""
import html, json, os, re, datetime, glob, sys
sys.path.insert(0, os.path.dirname(__file__))

ROOT = os.path.join(os.path.dirname(__file__), '..', 'site')
D = 'https://hoadalat.com.vn'
e = html.escape

ART_CSS = """
.ahead{background:var(--paper);border-bottom:1px solid var(--line)}
.ahead .wrap{display:grid;grid-template-columns:minmax(0,1fr) 240px;gap:48px;align-items:end;padding-top:36px;padding-bottom:36px}
.crumb{font-size:.9rem;color:var(--muted);margin:0 0 14px}.crumb a{color:var(--muted)}
.ahead h1{font-size:clamp(1.9rem,4.2vw,2.9rem);margin:0 0 14px;max-width:22ch}
.meta{font-size:.9rem;color:var(--muted);margin:0 0 16px}
.lede{font-size:1.12rem;max-width:62ch;margin:0}
.plate{background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:14px 14px 12px;text-align:left}
.plate svg{display:block;width:100%;height:auto}
.plate b{display:block;border-top:1px dashed var(--line);margin-top:8px;padding-top:8px;font-weight:600}
.plate i{font:italic 500 .9rem var(--serif);color:var(--muted)}
.abody .wrap{display:grid;grid-template-columns:minmax(0,1fr) 260px;gap:56px;padding-top:40px;padding-bottom:64px}
.art{max-width:70ch}
.art h2{font-size:clamp(1.5rem,2.8vw,1.9rem);margin:2.2em 0 .5em;scroll-margin-top:84px}
.art h2:first-child,.tocm+h2{margin-top:0}
.art h3{font-size:1.15rem;margin:1.6em 0 .4em}
.art p,.art li{line-height:1.75}.art li{margin:.35em 0}
.art table{width:100%;border-collapse:collapse;margin:18px 0;font-size:.94rem;background:var(--paper);border-top:1.5px solid var(--ink)}
.art th,.art td{border-bottom:1px solid var(--line);padding:9px 10px;text-align:left;vertical-align:top}
.art th{font-weight:600;background:var(--soft)}
.tablewrap{overflow-x:auto;-webkit-overflow-scrolling:touch}
@media(max-width:640px){.tablewrap table{min-width:560px}}
.art .note{background:#fbf3dc;border-left:3px solid var(--sun);padding:12px 16px;border-radius:0 6px 6px 0;margin:18px 0}
.art .src{font-size:.9rem;padding-left:20px}.art .src li{margin:.25em 0}
.toc{position:sticky;top:88px;align-self:start;font-size:.92rem}
.toc b{display:block;font:600 1rem var(--serif);margin-bottom:8px}
.toc ol{list-style:none;margin:0;padding:0;border-left:1.5px solid var(--line)}
.toc a{display:block;padding:5px 0 5px 14px;color:var(--muted);text-decoration:none;margin-left:-1.5px;border-left:1.5px solid transparent}
.toc a:hover,.toc a.on{color:var(--accent);border-left-color:var(--accent)}
.tocm{display:none}
.rel{margin-top:48px;border-top:1.5px solid var(--ink)}
.rel h2{margin-top:24px!important}
.rel .lib{grid-template-columns:1fr 1fr;border-top:0}
@media (max-width:960px){.ahead .wrap{grid-template-columns:1fr 150px;gap:24px}.abody .wrap{grid-template-columns:1fr}.toc{display:none}
.tocm{display:block;border:1px solid var(--line);border-radius:6px;padding:4px 14px;background:var(--paper);margin:0 0 24px}.tocm summary{font-size:1rem}.tocm ol{margin:8px 0 6px;padding-left:20px}
.tocm details{border:0;padding:8px 0}}
@media (max-width:560px){.ahead .wrap{grid-template-columns:1fr}.plate{display:none}.rel .lib{grid-template-columns:1fr}}
"""


def build_article(a):
    """a: slug, title, desc, h1, lede, date, modified, sections[(id, h2, html)], faq[(q,a)],
    sources[(label,url)], related[(label,href)]"""
    import home
    from catalog import C, G, fig
    url = '%s/%s/' % (D, a['slug'])
    meta = C.get(a['slug'], (a['h1'].split(':')[0], '', 'bouquet', '#a8336a', '#e2b340', 'cam-nang'))
    name, latin, kind, c1, c2, grp = meta
    toc_items = [(i, h) for i, h, _ in a['sections']] + [('hoi-dap', 'Hỏi đáp'), ('nguon', 'Nguồn tham khảo')]
    toc = ''.join('<li><a href="#%s">%s</a></li>' % (i, e(h)) for i, h in toc_items)
    wraptables = lambda c: re.sub(r'(<table>.*?</table>)', r'<div class="tablewrap">\1</div>', c, flags=re.S)
    body = ''.join('<h2 id="%s">%s</h2>%s' % (i, e(h), wraptables(c)) for i, h, c in a['sections'])
    faq = ''.join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(x)) for q, x in a['faq'])
    src = ''.join('<li><a href="%s" rel="noopener" target="_blank">%s</a></li>' % (e(u), e(l)) for l, u in a['sources'])
    arts = home.articles()
    rel = ''
    for l, h in a.get('related', []):
        s = h.strip('/')
        if s in C:
            title = arts.get(s, (l, ''))[0]
            rel += '<a class="item" href="%s"><span class="th">%s</span><span><h3>%s</h3><p>%s</p></span></a>' % (
                e(h), fig(s), e(title), e(arts.get(s, ('', ''))[1]))
    from flora import flower
    plate = '<figure class="plate">%s<b>%s</b>%s</figure>' % (flower(kind, c1, c2, '', name), e(name), ('<i>%s</i>' % e(latin)) if latin else '')
    img = D + ('/og/%s.png' % a['slug'] if os.path.exists(os.path.join(ROOT, 'og', a['slug'] + '.png')) else '/og.png')
    date = datetime.date.fromisoformat(a.get('modified', a['date'])).strftime('%d/%m/%Y')
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": url + "#article", "headline": a['h1'], "description": a['desc'],
         "inLanguage": "vi", "datePublished": a['date'], "dateModified": a.get('modified', a['date']),
         "image": img, "mainEntityOfPage": url,
         "author": {"@type": "Organization", "name": "hoadalat.com.vn", "url": D + "/"},
         "publisher": {"@type": "Organization", "@id": D + "/#org", "name": "hoadalat.com.vn", "logo": {"@type": "ImageObject", "url": D + "/logo.png"}}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Trang chủ", "item": D + "/"},
            {"@type": "ListItem", "position": 2, "name": G[grp], "item": D + "/#thu-vien"},
            {"@type": "ListItem", "position": 3, "name": a['h1'], "item": url}]},
        {"@type": "FAQPage", "inLanguage": "vi", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": x}} for q, x in a['faq']]}]}
    extra = ('\n<meta property="article:published_time" content="%s"><meta property="article:modified_time" content="%s">'
             % (a['date'], a.get('modified', a['date'])))
    out = f"""<!DOCTYPE html>
<html lang="vi">
<head>
{home.head(a['title'], a['desc'], url, 'article', extra, img)}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<style>{home.CSS}{ART_CSS}</style>
</head>
<body>
{home.header('/')}
<main id="noi-dung">
<div class="ahead"><div class="wrap"><div>
<p class="crumb"><a href="/">Trang chủ</a> › <a href="/#thu-vien">{e(G[grp])}</a></p>
<h1>{e(a['h1'])}</h1>
<p class="meta">Cập nhật {date}</p>
<p class="lede">{a['lede']}</p>
</div>{plate}</div></div>
<div class="abody"><div class="wrap">
<article class="art">
<details class="tocm"><summary>Mục lục</summary><ol>{toc}</ol></details>
{body}
<h2 id="hoi-dap">Hỏi đáp</h2>{faq}
<h2 id="nguon">Nguồn tham khảo</h2><ul class="src">{src}</ul>
{('<div class="rel"><h2>Đọc thêm</h2><div class="lib">' + rel + '</div></div>') if rel else ''}
</article>
<nav class="toc" aria-label="Mục lục"><b>Trong bài này</b><ol>{toc}</ol></nav>
</div></div>
</main>
{home.footer()}
{home.NAVJS}
<script>(function(){{var L=[].slice.call(document.querySelectorAll('.toc a'));if(!('IntersectionObserver' in window))return;
var o=new IntersectionObserver(function(es){{es.forEach(function(x){{if(x.isIntersecting){{L.forEach(function(a){{a.classList.toggle('on',a.getAttribute('href')==='#'+x.target.id)}})}}}})}},{{rootMargin:'-20% 0px -70% 0px'}});
document.querySelectorAll('.art h2[id]').forEach(function(h){{o.observe(h)}});}})();</script>
</body>
</html>
"""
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
            if '.' in h.rsplit('/', 1)[-1]:  # tệp tĩnh: chỉ kiểm tra tồn tại
                if not os.path.exists(os.path.join(ROOT, h.strip('/'))):
                    bad.append((os.path.relpath(p, ROOT), h))
                continue
            t = os.path.join(ROOT, h.strip('/'), 'index.html') if not h.endswith('.html') else os.path.join(ROOT, h.strip('/'))
            if h != '/' and not os.path.exists(t):
                bad.append((os.path.relpath(p, ROOT), h))
        for blk in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            json.loads(blk)
    return bad
