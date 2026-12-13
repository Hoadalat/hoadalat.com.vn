#!/usr/bin/env python3
"""Chụp ảnh web vừa build ở cỡ máy tính và điện thoại để kiểm tra giao diện.

    python3 preview.py dist            # tạo dist-preview-desktop.png và dist-preview-phone.png
Cần Playwright (có sẵn trong môi trường làm việc của Claude). Ảnh chỉ để kiểm tra, không tải lên host.
"""
import os, sys
from playwright.sync_api import sync_playwright

out = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else "dist")
with sync_playwright() as p:
    b = p.chromium.launch()
    for w, name in [(1280, "desktop"), (390, "phone")]:
        pg = b.new_page(viewport={"width": w, "height": 900})
        errs = []
        pg.on("pageerror", lambda ex: errs.append(str(ex)))
        pg.goto("file://" + os.path.join(out, "index.html")); pg.wait_for_timeout(600)
        wide = pg.evaluate("document.documentElement.scrollWidth > innerWidth + 1")
        path = f"{out}-preview-{name}.png"
        pg.screenshot(path=path, full_page=True)
        print(f"{name}: {path}" + ("  ⚠️ trang bị tràn ngang" if wide else "") + (f"  ⚠️ lỗi JS: {errs}" if errs else ""))
    b.close()
