#!/usr/bin/env python3
"""Tạo ảnh chia sẻ riêng (1200x630) cho từng bài: site/og/<slug>.png

Chạy từ gốc repo:  python3 tools/og.py            # tạo ảnh còn thiếu
                   python3 tools/og.py --all      # tạo lại tất cả
                   python3 tools/og.py slug1 slug2
Cần: playwright (pip install playwright) và Chrome/Chromium.
"""
import asyncio, glob, html, os, re, sys, base64
sys.path.insert(0, os.path.dirname(__file__))
import home
from catalog import C, G
from flora import flower

ROOT = home.ROOT
OUT = os.path.join(ROOT, 'og')
FONTDIR = os.path.join(ROOT, 'fonts')
VI = 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9'


def _font(fam, file, rng):
    data = base64.b64encode(open(os.path.join(FONTDIR, file), 'rb').read()).decode()
    return "@font-face{font-family:%s;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}" % (fam, data, rng)


CSS = (_font('P', 'playfair-display-latin-700-normal.woff2', 'U+0000-00FF,U+2000-206F') +
       _font('P', 'playfair-display-vietnamese-700-normal.woff2', VI) +
       _font('PI', 'playfair-display-latin-500-italic.woff2', 'U+0000-00FF') +
       _font('B', 'be-vietnam-pro-latin-500-normal.woff2', 'U+0000-00FF,U+2000-206F') +
       _font('B', 'be-vietnam-pro-vietnamese-500-normal.woff2', VI))


def page(slug, h1):
    name, latin, kind, c1, c2, grp = C[slug]
    title = h1.split(':')[0]
    sub = h1.split(':', 1)[1].strip() if ':' in h1 else ''
    sub = sub[:1].upper() + sub[1:]
    size = 74 if len(title) <= 22 else (62 if len(title) <= 32 else 52)
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
body{{margin:0;width:1200px;height:630px;background:#eef2ec;font-family:B;color:#163828;display:grid;grid-template-columns:1fr 380px;overflow:hidden}}
.t{{padding:64px 40px 56px 72px;display:flex;flex-direction:column}}
.site{{font-size:24px;color:#a8336a}}.g{{font-size:22px;color:#4e6357;margin-top:6px}}
h1{{font:700 {size}px/1.08 P;margin:auto 0 18px}}
p{{font-size:29px;line-height:1.35;color:#4e6357;margin:0}}
.plate{{background:#fafbf8;border-left:1px solid #cdd8cf;display:flex;flex-direction:column;justify-content:center;padding:36px 44px}}
.plate svg{{width:100%;height:440px}}
.plate b{{display:block;border-top:2px dashed #cdd8cf;padding-top:12px;font-size:28px}}
.plate i{{font:500 24px PI;color:#4e6357}}
</style></head><body><div class="t"><div class="site">hoadalat.com.vn</div><div class="g">{html.escape(G[grp])}</div>
<h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p></div>
<div class="plate">{flower(kind, c1, c2)}<b>{html.escape(name)}</b>{('<i>%s</i>' % html.escape(latin)) if latin else ''}</div></body></html>'''


async def render(jobs):
    from playwright.async_api import async_playwright
    exe = next((p for p in ['/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'] if os.path.exists(p)), None)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': 1200, 'height': 630})
        for slug, h in jobs:
            await pg.set_content(h)
            await pg.wait_for_timeout(150)
            await pg.screenshot(path=os.path.join(OUT, slug + '.png'))
        await b.close()


def main(args):
    os.makedirs(OUT, exist_ok=True)
    arts = home.articles()
    want = [a for a in args if not a.startswith('--')] or list(arts)
    jobs = [(s, page(s, arts[s][0])) for s in want if s in arts and
            ('--all' in args or [a for a in args if not a.startswith('--')] or not os.path.exists(os.path.join(OUT, s + '.png')))]
    asyncio.run(render(jobs))
    print('ảnh chia sẻ đã tạo:', len(jobs))


if __name__ == '__main__':
    main(sys.argv[1:])
