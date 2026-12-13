from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='hoa-cuc-da-lat',
    date='2026-12-13',
    title='Hoa cúc Đà Lạt: các loại cúc, cách chọn và chăm cho bền',
    desc='Hoa cúc Đà Lạt: cúc lưới, cúc mai, cúc chùm và các loại phổ biến; cách chọn cúc tươi, chăm cúc cắt cành bền lâu và xử lý lá vàng.',
    h1='Hoa cúc Đà Lạt: các loại cúc phổ biến, cách chọn và chăm cho bền lâu',
    lede='Cúc là loại hoa trồng nhiều nhất ở Đà Lạt và cũng là hoa “bền” nhất trong bình nếu chăm đúng. Từ bó cúc lưới cắm bàn thờ ngày rằm đến cúc mai cam ngày Tết, bài này giúp bạn <strong>phân biệt các loại cúc</strong>, <strong>chọn cúc tươi</strong> và <strong>giữ cúc đẹp lâu, không vàng lá</strong>.',
    sections=[
        ('cac-loai', 'Các loại cúc Đà Lạt thường gặp', '''
<p>Theo ước tính được báo chí dẫn lại, khoảng 60–70% diện tích hoa Đà Lạt mỗi năm là các giống cúc mới; phần còn lại là hồng, cẩm chướng, cát tường, lily… Cúc được trồng nhiều ở làng hoa Thái Phiên, Vạn Thành và nhiều vùng hoa quanh Đà Lạt.</p>
<table><tr><th>Loại cúc</th><th>Đặc điểm</th><th>Hay dùng</th></tr>
<tr><td>Cúc đơn bông to (cúc lưới)</td><td>Mỗi cành một bông to, nụ được bọc lưới để bông tròn đều</td><td>Cắm bàn thờ, ngày rằm, Tết, lễ</td></tr>
<tr><td>Cúc chùm (cúc nhánh)</td><td>Mỗi cành nhiều bông nhỏ, nhiều màu</td><td>Cắm bình gia đình, bó hoa, trang trí</td></tr>
<tr><td>Cúc mai cam</td><td>Cúc cắt cành màu vàng cam, rất phổ biến ở Đà Lạt</td><td>Chưng Tết, bàn thờ</td></tr>
<tr><td>Cúc họa mi, cúc nhỏ trang trí</td><td>Bông nhỏ, nhẹ nhàng</td><td>Phối bó hoa, trang trí quán</td></tr>
<tr><td>Cúc chậu</td><td>Trồng sẵn trong chậu, nhiều màu</td><td>Chưng Tết, quà biếu, trang trí cửa hàng</td></tr>
</table>
<p>Tên giống cúc rất nhiều và thay đổi theo từng mùa giống mới; người bán thường gọi theo màu và dáng bông.</p>'''),
        ('chon-hoa', 'Cách chọn hoa cúc tươi', '''
<ul>
<li><strong>Nhìn lá trước:</strong> lá xanh đậm, không vàng, không héo mép. Lá cúc thường xuống sắc trước bông, nên lá là dấu hiệu tốt nhất để biết cúc mới hay cũ.</li>
<li><strong>Bông:</strong> cánh tươi, căng, không thâm mép; với cúc đơn, nhụy giữa còn chặt.</li>
<li><strong>Độ nở:</strong> muốn chưng lâu thì chọn cúc nở khoảng 70–80%. Khác hồng, cúc mua nụ quá non thường khó nở hết trong bình.</li>
<li><strong>Cuống:</strong> chắc, gốc không thâm nhớt.</li>
<li><strong>Mua sỉ:</strong> cúc lưới, cúc chùm thường bán theo bó (thường 10 cành/bó); hỏi rõ loại, màu, độ nở và cách đóng thùng.</li>
</ul>'''),
        ('cham-soc', 'Cách chăm hoa cúc cắt cành bền lâu', '''
<ol>
<li><strong>Tỉa lá ở khoảng 1/3 dưới của cành</strong> – phần sẽ ngâm trong nước.</li>
<li><strong>Cắt lại gốc khoảng 2–3 cm</strong>, cắt xiên, rồi cắm ngay vào bình nước sạch. Cúc thân hơi cứng, nên dùng dao hoặc kéo sắc để không dập gốc.</li>
<li><strong>Thay nước, rửa bình và cắt lại gốc mỗi 2–3 ngày.</strong> Với cúc, thứ quyết định độ bền chủ yếu là cuống hút nước tốt – nước bẩn làm tắc cuống nhanh.</li>
<li>Đặt bình nơi thoáng mát, tránh nắng gắt.</li>
</ol>'''),
        ('luu-y', 'Lưu ý về hoa cúc', '''
<ul>
<li><strong>Vàng lá là vấn đề hay gặp nhất của cúc cắt cành</strong> – lá thường vàng trước khi bông tàn. Khi lá dưới vàng, tỉa bỏ để bó hoa vẫn gọn đẹp; dùng gói dưỡng hoa có đường giúp lá giữ xanh lâu hơn.</li>
<li><strong>Cúc ít nhạy với khí ethylene</strong> hơn nhiều loại hoa khác, nên để gần trái cây không ảnh hưởng nhiều như với lily hay cẩm chướng – nhưng vẫn nên để nơi mát.</li>
<li><strong>Cúc vận chuyển đi xa</strong> cần được cắt lại gốc và cắm nước ngay khi tới; bó cúc để khô lâu sẽ héo lá rất nhanh.</li>
<li>Một số người có thể bị ngứa da khi tiếp xúc lâu với nhựa, lá cúc – nên đeo găng khi tỉa số lượng lớn.</li>
<li>Giá cúc lên xuống mạnh theo mùa vụ: sát Tết có năm giá cúc giảm sâu vì nguồn hàng dồi dào – nên hỏi giá trực tiếp trước khi đặt.</li>
</ul>'''),
    ],
    faq=[
        ('Hoa cúc Đà Lạt có những loại nào?', 'Phổ biến nhất là cúc đơn bông to (cúc lưới), cúc chùm (nhiều bông nhỏ trên một cành), cúc mai cam, cúc họa mi và cúc chậu.'),
        ('Làm sao để cúc cắt cành không bị vàng lá?', 'Tỉa lá ở phần ngâm nước, thay nước và cắt lại gốc mỗi 2–3 ngày, dùng gói dưỡng hoa có đường; lá dưới vàng thì tỉa bỏ.'),
        ('Nên mua cúc nở bao nhiêu để chưng lâu?', 'Khoảng 70–80%. Cúc mua nụ quá non thường khó nở hết trong bình.'),
        ('Một bó cúc lưới có bao nhiêu cành?', 'Thường khoảng 10 cành một bó, nhưng có thể khác tùy nơi bán – nên hỏi rõ khi mua sỉ.'),
        ('Hoa cúc có cần để xa trái cây không?', 'Cúc ít nhạy với khí ethylene từ trái cây chín hơn nhiều loại hoa khác, nhưng vẫn nên đặt nơi mát, tránh nắng để hoa bền.'),
    ],
    sources=[
        ('VnExpress – Hoa thơm, trái ngọt ở Đà Lạt', 'https://vnexpress.net/hoa-thom-trai-ngot-o-da-lat-2930210.html'),
        ('Nông nghiệp & Môi trường – Nông dân Lâm Đồng thận trọng vụ hoa Tết (cúc lưới, mai cam)', 'https://nongnghiepmoitruong.vn/nong-dan-lam-dong-than-trong-vu-hoa-tet-d794090.html'),
        ('Báo Mới – Giá hoa cúc, lay ơn giảm mạnh ngày cận Tết', 'https://baomoi.com/gia-hoa-cuc-lay-on-giam-manh-ngay-can-tet-c51286941.epi'),
        ('UC Davis Postharvest – Chrysanthemum: recommendations for maintaining postharvest quality', 'https://postharvest.ucdavis.edu/node/9126'),
        ('Clemson University – Leaf senescence in cut chrysanthemums (luận văn)', 'https://open.clemson.edu/all_theses/4180'),
    ],
    related=[('Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn', '/cach-chon-hoa-tuoi-lau/'),
             ('Hoa hồng Đà Lạt: cách chọn, chăm sóc, lưu ý', '/hoa-hong-da-lat/'),
             ('Hoa Tết Đà Lạt 2027', '/hoa-tet-da-lat-2027/')],
)

if __name__ == '__main__':
    print(build_article(A))
    print('sitemap:', refresh_sitemap())
    print('links:', check_links())
