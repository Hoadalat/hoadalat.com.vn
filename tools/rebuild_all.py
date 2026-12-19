"""Dựng lại mọi bài từ các tệp gen_*.py rồi trang chủ, sitemap. Chạy từ gốc repo: python3 tools/rebuild_all.py"""
import glob, importlib, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from article import build_article, refresh_sitemap, check_links
import home, og
og.main([])  # tạo ảnh chia sẻ còn thiếu cho bài mới
n = 0
for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'gen_*.py'))):
    m = importlib.import_module(os.path.basename(p)[:-3])
    if hasattr(m, 'A'):
        build_article(m.A); n += 1
    else:
        print('bỏ qua (không có A):', p)
build_rounds = 2  # chạy lại lần 2 để khối "Đọc thêm" lấy đúng tiêu đề mới
for p in sorted(glob.glob(os.path.join(os.path.dirname(__file__), 'gen_*.py'))):
    m = importlib.import_module(os.path.basename(p)[:-3])
    if hasattr(m, 'A'): build_article(m.A)
print('bài:', n, '| trang chủ:', home.home(), '| sitemap:', refresh_sitemap(), '| link hỏng:', check_links())
