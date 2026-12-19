"""Dùng: python3 tools/publish_batch.py gen_a gen_b ...  (chạy từ gốc repo)
Dựng bài, thêm vào trang chủ (mục posts, lên đầu), build trang chủ, sitemap, kiểm tra, đánh [x] trong ke-hoach.md."""
import sys, os, json, re, html, importlib, subprocess, shutil
sys.path.insert(0, 'tools')
from article import build_article, refresh_sitemap, check_links
TAGS = {}
j = json.load(open('sites/hoadalat.json'))
posts = None
def walk(o):
    global posts
    if isinstance(o, dict):
        if o.get('type') == 'posts': posts = o
        for v in o.values(): walk(v)
    elif isinstance(o, list):
        for v in o: walk(v)
walk(j)
plan = open('ke-hoach.md').read()
for name in sys.argv[1:]:
    m = importlib.import_module(name); A = m.A
    build_article(A)
    s = open('site/%s/index.html' % A['slug']).read()
    main = re.search(r'<main.*?</main>', s, re.S).group(0)
    words = len(html.unescape(re.sub(r'<[^>]+>', ' ', main)).split())
    t = html.unescape(re.search(r'<title>(.*?)</title>', s).group(1)); d = A['desc']
    print(A['slug'], 'từ=%d' % words, 'title=%d' % len(t), 'desc=%d' % len(d))
    assert len(t) <= 65 and 110 <= len(d) <= 160 and s.count('<h1') == 1, A['slug']
    href = '/%s/' % A['slug']
    items = posts['items']
    found = [it for it in items if it.get('href') == href or it.get('title') == A['h1']]
    tag = getattr(m, 'TAG', A['h1'].split(':')[0][:22])
    text = getattr(m, 'TEXT', A['desc'][:150])
    if found:
        found[0].update(href=href)
    else:
        # bài trong danh sách "chưa có link" cùng chủ đề?
        cand = [it for it in items if not it.get('href') and it['title'].split(':')[0] == A['h1'].split(':')[0]]
        if cand: cand[0].update(href=href, title=A['h1'])
        else: items.insert(0, {"tag": tag, "title": A['h1'], "text": text, "href": href})
    plan = re.sub(r'- \[[ ~]\] %s ' % re.escape(A['slug']), '- [x] %s ' % A['slug'], plan)
open('ke-hoach.md', 'w').write(plan)
json.dump(j, open('sites/hoadalat.json', 'w'), ensure_ascii=False, indent=1)
subprocess.run(['python3', 'tools/build.py', 'sites/hoadalat.json', '--out', '/tmp/hdl-build'], check=True, stdout=subprocess.DEVNULL)
shutil.copy('/tmp/hdl-build/index.html', 'site/index.html')
print('sitemap', refresh_sitemap(), 'link hỏng', check_links())
