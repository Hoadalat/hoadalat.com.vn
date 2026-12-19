#!/usr/bin/env python3
"""Tạo ảnh ghim Pinterest dọc 1000x1500 cho từng bài: site/pin/<slug>.png

Chạy từ gốc repo:  python3 tools/pin.py            # tạo ảnh còn thiếu
                   python3 tools/pin.py --all      # tạo lại tất cả
"""
import asyncio, html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import home
from catalog import C, G
from flora import flower
from og import CSS

ROOT = home.ROOT
OUT = os.path.join(ROOT, 'pin')


def page(slug, h1):
    name, latin, kind, c1, c2, grp = C[slug]
    title = h1.split(':')[0].split(' – ')[0]
    sub = h1.split(':', 1)[1].strip() if ':' in h1 else (h1.split(' – ', 1)[1] if ' – ' in h1 else '')
    sub = sub[:1].upper() + sub[1:]
    size = 96 if len(title) <= 20 else (80 if len(title) <= 30 else 64)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
body{{margin:0;width:1000px;height:1500px;background:#eef2ec;font-family:B;color:#163828;display:flex;flex-direction:column;overflow:hidden}}
.plate{{background:#fafbf8;border-bottom:1px solid #cdd8cf;height:820px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative}}
.plate svg{{width:560px;height:650px}}
.plate .lb{{position:absolute;left:64px;bottom:40px;font-size:30px}}
.plate .lb i{{font:500 26px PI;color:#4e6357;margin-left:10px}}
.t{{flex:1;padding:56px 72px 60px;display:flex;flex-direction:column}}
.g{{font-size:28px;color:#4e6357}}
h1{{font:700 {size}px/1.06 P;margin:18px 0 22px;text-wrap:balance}}
p{{font-size:36px;line-height:1.35;color:#4e6357;margin:0}}
.site{{margin-top:auto;font-size:34px;color:#a8336a;border-top:2px dashed #cdd8cf;padding-top:22px}}
</style></head><body>
<div class="plate">{flower(kind, c1, c2)}<div class="lb">{html.escape(name)}{('<i>%s</i>' % html.escape(latin)) if latin else ''}</div></div>
<div class="t"><div class="g">{html.escape(G[grp])}</div><h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p>
<div class="site">hoadalat.com.vn</div></div></body></html>'''


async def render(jobs):
    from playwright.async_api import async_playwright
    exe = next((p for p in ['/usr/bin/google-chrome', '/usr/bin/chromium'] if os.path.exists(p)), None)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 1000, 'height': 1500})
        for slug, h in jobs:
            await pg.set_content(h)
            await pg.wait_for_timeout(150)
            await pg.screenshot(path=os.path.join(OUT, slug + '.png'))
        await b.close()


def main(args):
    os.makedirs(OUT, exist_ok=True)
    arts = home.articles()
    jobs = [(s, page(s, arts[s][0])) for s in arts if s in C and
            ('--all' in args or not os.path.exists(os.path.join(OUT, s + '.png')))]
    asyncio.run(render(jobs))
    print('ảnh ghim đã tạo:', len(jobs))


if __name__ == '__main__':
    main(sys.argv[1:])
