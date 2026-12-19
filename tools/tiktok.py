#!/usr/bin/env python3
"""Video dọc 1080x1920 cho TikTok từ kịch bản dạng thẻ (không nhạc – thêm nhạc trong app).

python3 tools/tiktok.py            # dựng tất cả video trong VIDEOS
python3 tools/tiktok.py meo-hoa    # dựng một video
Kết quả: /home/claude/tiktok/<ten>.mp4
"""
import asyncio, html, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from flora import flower
from og import CSS

OUT = '/home/claude/tiktok'
W, H, FPS = 1080, 1920, 30

# mỗi thẻ: (số/nhãn nhỏ, tiêu đề, dòng phụ, (kiểu hình, màu1, màu2), giây)
VIDEOS = {
    'meo-giu-hoa-tuoi-lau': [
        ('Mẹo hay', 'Hoa mua về 2 ngày đã héo?', '6 mẹo giữ hoa cắt cành tươi lâu', ('ranunculus', '#f08a8a', '#f3c6d3'), 2.8),
        ('Mẹo 1', 'Rửa sạch bình', 'Vi khuẩn trong bình bẩn làm tắc cuống, hoa héo rất nhanh', ('vase', '#8fb8d8', '#e46a8f'), 3.4),
        ('Mẹo 2', 'Tỉa lá dưới mực nước', 'Lá ngâm nước sẽ thối và nuôi vi khuẩn', ('lisianthus', '#8b6bb8', '#f2d7e6'), 3.4),
        ('Mẹo 3', 'Cắt vát gốc khoảng 2 cm', 'Với hoa hồng, cắt ngay trong chậu nước để bọt khí không lọt vào cuống', ('rose', '#c2385f', '#7d1e3c'), 3.8),
        ('Mẹo 4', 'Thay nước 2–3 ngày một lần', 'Mỗi lần thay, rửa bình và cắt lại gốc một chút', ('carnation', '#e46a8f', '#c2385f'), 3.4),
        ('Mẹo 5', 'Để xa trái cây chín', 'Trái cây chín tỏa khí ethylene làm hoa nhanh già, nụ khó nở', ('lily', '#f3c6d3', '#c2385f'), 3.6),
        ('Mẹo 6', 'Bỏ aspirin, đồng xu vào bình?', 'Không có tác dụng. Gói dưỡng hoa mới thật sự giúp hoa bền', ('gerbera', '#f08a3c', '#e2b340'), 3.8),
        ('', 'Lưu lại để dùng nhé!', 'Hướng dẫn đầy đủ tại hoadalat.com.vn', ('baby', '#ffffff', '#9fb3a6'), 3.2),
    ],
    'lich-mua-hoa-tet-2027': [
        ('Tết Đinh Mùi', 'Tết 2027 mua hoa ngày nào cho bền?', 'Lịch mua hoa Tết từ vựa hoa Đà Lạt', ('cymbidium', '#e9c74a', '#b0305a'), 2.8),
        ('Ghi nhớ', 'Mùng 1 Tết: thứ Bảy 6/2/2027', 'Năm nay không có 30 Tết – 29 tháng Chạp (5/2) là tất niên', ('calendar', '#c2385f', '#e2b340'), 3.8),
        ('Hoa chậu', 'Lan hồ điệp, địa lan: chọn sớm', 'Đặt khi còn nhiều lựa chọn, hỏi kỹ độ nở – địa lan có năm nở sớm hơn Tết', ('orchid', '#f2d7e6', '#c2385f'), 4.0),
        ('Hoa cắt cành', 'Mua 26 – 28 tháng Chạp', 'Tức 2 – 4/2/2027. Chọn hoa còn nụ để chưng qua mùng', ('vase', '#d8324a', '#e9b93a'), 3.8),
        ('Lay ơn', 'Chọn cành vài nụ dưới đã hé màu', 'Ngắt bông héo phía dưới để nụ trên tiếp tục nở', ('spike', '#d8324a', '#f3c6d3'), 3.6),
        ('Lily', 'Mua khi nụ còn khép hoặc vừa hé', 'Tỉa nhị phấn khi hoa vừa nở để phấn không bám áo, khăn bàn', ('lily', '#f3c6d3', '#c2385f'), 3.8),
        ('Cúc', 'Bền, giá dễ chịu', 'Loại hoa trồng nhiều nhất Đà Lạt, hợp cắm bình lâu ngày', ('chrys', '#f0d36a', '#e9b93a'), 3.4),
        ('', 'Lưu lại cho Tết này nhé!', 'Xem đầy đủ tại hoadalat.com.vn', ('box', '#d8324a', '#e9b93a'), 3.2),
    ],
    'festival-hoa-da-lat-2026': [
        ('20/12 – 3/1', 'Festival Hoa Đà Lạt 2026', 'Những mốc người mê hoa đừng bỏ lỡ', ('dahlia', '#e2507a', '#f3c6d3'), 2.8),
        ('Khai mạc', 'Tối 20/12/2026', 'Quảng trường Lâm Viên', ('sunflower', '#e2b340', '#7a4a1e'), 3.2),
        ('Đường hoa', 'Không gian hoa quanh hồ Xuân Hương', 'Từ 17/12/2026 đến 3/1/2027', ('hydrangea', '#8fb8d8', '#b9a3d6'), 3.6),
        ('Đi sớm kẻo lỡ', 'Triển lãm lan hồ điệp', 'Chỉ đến 23/12, tại Trường Cao đẳng Đà Lạt', ('orchid', '#f2d7e6', '#c2385f'), 3.8),
        ('Mua hoa', 'Phiên chợ Rau – Hoa', '24/12 – 3/1, Quảng trường Lâm Viên và đường Hồ Tùng Mậu', ('basket', '#c2385f', '#e2b340'), 3.8),
        ('Bế mạc', 'Chào năm mới 2027', 'Tối 31/12, Quảng trường Lâm Viên', ('tulip', '#d8324a', '#f3c6d3'), 3.2),
        ('', 'Giờ mở cửa nên kiểm tra lại tại chỗ', 'Lịch chi tiết và cách mua hoa mang về: hoadalat.com.vn', ('pansy', '#8b6bb8', '#e9c74a'), 3.4),
    ],
}


def card(i, n, tag, title, sub, fig):
    kind, c1, c2 = fig
    size = 120 if len(title) <= 18 else (100 if len(title) <= 28 else 84)
    dots = ''.join('<i class="%s"></i>' % ('on' if k == i else '') for k in range(n))
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}
body{{margin:0;width:{W}px;height:{H}px;background:#eef2ec;font-family:B;color:#163828;overflow:hidden;position:relative}}
.top{{position:absolute;top:150px;left:90px;right:90px;display:flex;justify-content:space-between;align-items:center;font-size:38px;color:#a8336a}}
.dots i{{display:inline-block;width:18px;height:18px;border-radius:50%;background:#cdd8cf;margin-left:10px}}.dots i.on{{background:#a8336a}}
.fig{{position:absolute;top:250px;left:0;right:0;height:820px;display:flex;justify-content:center}}
.fig svg{{height:820px;width:700px}}
.t{{position:absolute;top:1090px;left:90px;right:170px}}
.tag{{display:inline-block;font-size:40px;background:#163828;color:#fafbf8;border-radius:40px;padding:10px 30px;margin-bottom:28px}}
h1{{font:700 {size}px/1.08 P;margin:0 0 28px;text-wrap:balance}}
p{{font-size:50px;line-height:1.35;color:#4e6357;margin:0;text-wrap:pretty}}
</style></head><body>
<div class="top"><span>hoadalat.com.vn</span><span class="dots">{dots}</span></div>
<div class="fig">{flower(kind, c1, c2)}</div>
<div class="t">{('<div class="tag">%s</div>' % html.escape(tag)) if tag else ''}<h1>{html.escape(title)}</h1><p>{html.escape(sub)}</p></div>
</body></html>'''


async def shots(name, cards):
    from playwright.async_api import async_playwright
    d = os.path.join(OUT, name)
    os.makedirs(d, exist_ok=True)
    exe = next((p for p in ['/usr/bin/google-chrome', '/usr/bin/chromium'] if os.path.exists(p)), None)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path=exe, args=['--no-sandbox']) if exe else await pw.chromium.launch()
        pg = await b.new_page(viewport={'width': W, 'height': H})
        for i, c in enumerate(cards):
            await pg.set_content(card(i, len(cards), *c[:4]))
            await pg.wait_for_timeout(150)
            await pg.screenshot(path=os.path.join(d, '%02d.png' % i))
        await b.close()
    return d


XF = 0.35  # giây mờ chồng giữa hai thẻ


def encode(name, cards, d):
    """Một lần mã hóa cho cả video: các thẻ mờ chồng sang nhau, khung đầu tiên hiện ngay (không màn đen)."""
    args, fl = ['ffmpeg', '-y', '-loglevel', 'error'], []
    for i, c in enumerate(cards):
        args += ['-framerate', str(FPS), '-i', os.path.join(d, '%02d.png' % i)]
        fl.append('[%d:v]format=yuv420p,loop=-1:1,trim=duration=%.2f,setpts=PTS-STARTPTS,fps=%d[s%d]' % (i, c[4], FPS, i))
    prev, off = 's0', 0.0
    for i in range(1, len(cards)):
        off += cards[i - 1][4] - XF
        fl.append('[%s][s%d]xfade=transition=fade:duration=%.2f:offset=%.2f[x%d]' % (prev, i, XF, off, i))
        prev = 'x%d' % i
    final = os.path.join(OUT, name + '.mp4')
    tmp = final + '.tmp.mp4'
    args += ['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-filter_complex', ';'.join(fl),
             '-map', '[%s]' % prev, '-map', '%d:a' % len(cards), '-shortest',
             '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-r', str(FPS),
             '-c:a', 'aac', '-movflags', '+faststart', tmp]
    subprocess.run(args, check=True)
    os.replace(tmp, final)
    return final


def main(args):
    names = [a for a in args if not a.startswith('--')] or list(VIDEOS)
    for n in names:
        d = asyncio.run(shots(n, VIDEOS[n]))
        if '--frames' not in args:
            print(encode(n, VIDEOS[n], d))


if __name__ == '__main__':
    main(sys.argv[1:])
