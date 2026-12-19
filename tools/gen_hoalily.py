from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='hoa-lily-da-lat',
    date='2026-12-19',
    title='Hoa lily Đà Lạt: cách chọn, chăm sóc và lưu ý để ly nở đẹp',
    desc='Hoa lily (ly) Đà Lạt: các loại ly thơm, ly kép, ly chậu; cách chọn cành nhiều nụ, chăm cho nụ nở hết, tỉa nhị tránh phấn và lưu ý an toàn cho mèo.',
    h1='Hoa lily Đà Lạt: cách chọn, chăm sóc và những lưu ý để ly nở đẹp, bền lâu',
    lede='Lily (người Việt hay gọi là hoa ly) là loại hoa sang và thơm, gần như không thể thiếu trên bàn khách ngày Tết. Khác với hồng hay cúc, cái hay của một cành ly là <strong>các nụ nở lần lượt</strong> trong nhiều ngày – nếu bạn biết <strong>chọn đúng độ nụ</strong>, <strong>chăm đúng cách</strong> và <strong>tỉa nhị đúng lúc</strong>. Bài này gom những điều cần biết khi mua và chưng lily Đà Lạt.',
    sections=[
        ('dac-diem', 'Lily Đà Lạt: đặc điểm và mùa vụ', '''
<p>Lily được trồng nhiều ở các làng hoa quanh Đà Lạt như Thái Phiên, Vạn Thành, và ở Đơn Dương. Phần lớn củ giống được nhập từ Hà Lan, nên chi phí đầu vào khá cao: báo Thanh tra (11/2024) kể một nhà vườn trồng khoảng 200.000 củ ly kép trên 8.000 m², tiền củ hơn 2 tỷ đồng; báo Nhân Dân (01/2026) kể một nhà vườn ở Thái Phiên trồng khoảng 70.000 củ ly kép, tiền củ hơn 1 tỷ đồng.</p>
<p>Theo các nhà vườn được báo chí phỏng vấn, lily cho hoa sau khoảng <strong>2–4 tháng</strong> kể từ khi trồng tùy giống. Với vụ Tết, nhà vườn thường xuống giống từ khoảng tháng 9 âm lịch và tính để cắt hoa quanh <strong>23 tháng Chạp</strong>. Thời tiết thất thường (ngày nắng gắt, đêm lạnh, sương dày) dễ làm hoa nở sớm, nở trễ hoặc nhiễm bệnh – đó là lý do lily sát Tết có năm khan, có năm dư.</p>
<div class="note">Tết Nguyên đán 2027 rơi vào ngày 6/2/2027. Lily cắt quanh 23 tháng Chạp (khoảng cuối tháng 1/2027) là lứa “đẹp” để chưng đúng Tết.</div>'''),
        ('cac-loai', 'Các loại lily thường gặp', '''
<table><tr><th>Loại</th><th>Đặc điểm</th><th>Hay dùng</th></tr>
<tr><td>Ly thơm (nhóm Oriental)</td><td>Bông to, hương đậm, nhiều màu: trắng, hồng, đỏ, vàng</td><td>Chưng phòng khách, Tết, quà biếu</td></tr>
<tr><td>Ly kép (ly cánh kép)</td><td>Nhiều lớp cánh, thường không có hoặc rất ít phấn</td><td>Tết, cưới hỏi, bó hoa cao cấp</td></tr>
<tr><td>Ly lùn, ly ít mùi (nhóm Asiatic và lai)</td><td>Bông nhỏ hơn, hương nhẹ hoặc không mùi, màu tươi</td><td>Phòng ngủ, nơi đông người, bàn ăn</td></tr>
<tr><td>Ly chậu</td><td>Trồng sẵn trong chậu, nhiều nụ, chưng được cả cây</td><td>Chưng Tết, trang trí cửa hàng</td></tr>
</table>
<p>Tên giống ở chợ thường gọi theo màu và dáng bông (ly trắng, ly hồng, ly kép…), vì giống củ nhập thay đổi theo từng mùa.</p>'''),
        ('chon-hoa', 'Cách chọn hoa lily', '''
<ul>
<li><strong>Đếm nụ:</strong> cành nhiều nụ cho thời gian chưng dài hơn. Nên hỏi người bán số nụ mỗi cành trước khi mua.</li>
<li><strong>Độ nụ theo mục đích:</strong> chưng lâu (như mua trước Tết vài ngày) thì chọn cành mà nụ dưới cùng đã lên màu, căng mọng nhưng chưa bung. Cần đẹp ngay (tặng, sự kiện trong ngày) thì chọn cành đã có 1 bông hé nở. Nụ còn xanh và nhỏ quá có thể không nở hết trong bình.</li>
<li><strong>Lá:</strong> xanh đều, không vàng, không có đốm nâu. Lá vàng ở cuối cành là dấu hiệu hoa để lâu.</li>
<li><strong>Nụ:</strong> không khô đầu, không thâm nâu – nụ khô nâu sẽ không nở.</li>
<li><strong>Cuống:</strong> thẳng, cứng, gốc không nhớt.</li>
<li><strong>Ly chậu:</strong> chọn chậu nhiều nụ đều, lá xanh từ gốc lên ngọn, cây đứng vững, giá thể ẩm vừa, không có mùi úng.</li>
<li><strong>Mua sỉ:</strong> hỏi rõ loại (thơm, kép, lùn), màu, số nụ mỗi cành, số cành mỗi bó và cách đóng thùng, ngày cắt.</li>
</ul>'''),
        ('cham-soc', 'Cách chăm hoa lily cắt cành', '''
<ol>
<li><strong>Mở giấy gói, tỉa lá ở phần sẽ ngâm nước</strong> để lá không thối trong bình.</li>
<li><strong>Cắt xiên gốc khoảng 2–3 cm</strong> bằng dao sắc, cắm ngay vào bình nước sạch. Có gói dưỡng hoa thì pha đúng liều – lily cần đường để các nụ nhỏ phía trên nở được.</li>
<li><strong>Dùng bình đủ nặng:</strong> cành lily cao, nhiều nụ nên dễ đổ.</li>
<li><strong>Thay nước, rửa bình và cắt lại gốc mỗi 2–3 ngày.</strong></li>
<li><strong>Tỉa nhị khi bông vừa nở</strong>, trước khi phấn khô và rơi (xem phần lưu ý). Việc này vừa tránh dính phấn, vừa giúp bông lâu tàn hơn.</li>
<li><strong>Ngắt bông đã tàn</strong> để cành gọn đẹp và các nụ còn lại nhận đủ nước.</li>
<li>Đặt bình nơi mát, tránh nắng gắt, tránh luồng gió nóng từ máy sưởi, và <strong>để xa trái cây chín</strong>.</li>
</ol>
<h3>Chăm lily chậu</h3>
<ul>
<li>Đặt nơi sáng nhưng không bị nắng gắt chiếu trực tiếp; nơi càng mát hoa càng lâu tàn.</li>
<li>Tưới khi mặt giá thể khô; không để chậu đọng nước dưới đáy vì củ dễ thối.</li>
<li>Tỉa nhị và ngắt bông tàn như lily cắt cành.</li>
</ul>'''),
        ('luu-y', 'Lưu ý về hoa lily', '''
<ul>
<li><strong>Phấn lily rất dễ làm bẩn:</strong> phấn cam/nâu dính vào áo, khăn trải bàn, cánh hoa trắng rất khó sạch. Tỉa nhị bằng tay (đeo găng hoặc dùng khăn giấy) hoặc nhíp ngay khi bông vừa bung. Nếu lỡ dính, đừng chà bằng tay hay nước ngay vì phấn sẽ loang; nên gỡ nhẹ bằng băng keo hoặc chổi khô trước.</li>
<li><strong>Lily nhạy với khí ethylene:</strong> khí này thoát ra từ trái cây chín và hoa tàn, làm nụ khó nở, bông mau rụng. Đừng đặt bình ly cạnh mâm ngũ quả.</li>
<li><strong>Vàng lá:</strong> lily để kho hoặc vận chuyển lâu thường vàng lá sớm. Vì vậy hỏi ngày cắt khi mua và cắm nước ngay khi nhận hàng.</li>
<li><strong>Hương ly thơm khá đậm:</strong> có người thấy nhức đầu khi để trong phòng kín, phòng ngủ. Nơi như vậy nên chọn ly kép hoặc ly ít mùi.</li>
<li><strong>Nguy hiểm cho mèo:</strong> theo Hiệp hội ASPCA (Mỹ), mọi bộ phận của cây lily (lá, hoa, phấn) và cả nước cắm lily đều có thể gây tổn thương thận nặng cho mèo, dù chỉ một lượng nhỏ – mèo có thể ngộ độc chỉ vì liếm phấn dính trên lông. Nhà có mèo không nên chưng lily; nếu nghi mèo đã tiếp xúc, đưa đi thú y ngay. Với chó, lily cũng có thể gây độc nhưng nhẹ hơn nhiều.</li>
<li><strong>Vận chuyển:</strong> chọn cành còn nụ (chưa nở) để gửi xe đi xa, xếp thùng chắc tay để nụ không gãy, giữ mát; nhận hàng thì cắt gốc, cắm nước ngay.</li>
</ul>'''),
    ],
    faq=[
        ('Nên mua lily nụ hay đã nở để chưng Tết?', 'Muốn chưng lâu, mua cành mà nụ dưới cùng đã lên màu nhưng chưa bung, khoảng vài ngày trước khi cần. Cần đẹp ngay thì chọn cành đã có một bông hé nở.'),
        ('Có nên cắt nhị hoa lily không?', 'Nên. Tỉa nhị ngay khi bông vừa nở, trước khi phấn khô rơi, giúp tránh phấn làm bẩn áo, khăn, cánh hoa và giúp bông lâu tàn hơn.'),
        ('Làm sao để nụ lily nở hết?', 'Chọn cành có nụ đã lên màu, cắt lại gốc, dùng gói dưỡng hoa có đường, thay nước 2–3 ngày một lần, ngắt bông tàn, để nơi mát và xa trái cây chín.'),
        ('Hoa lily có độc với mèo không?', 'Có. Theo ASPCA, mọi bộ phận của lily, kể cả phấn và nước cắm, có thể gây tổn thương thận nặng cho mèo. Nhà có mèo nên tránh chưng lily và đưa mèo đi thú y ngay nếu nghi tiếp xúc.'),
        ('Lily Đà Lạt trồng bao lâu thì có hoa?', 'Theo các nhà vườn được báo chí phỏng vấn, khoảng 2–4 tháng tùy giống. Vụ Tết thường xuống giống từ khoảng tháng 9 âm lịch để cắt quanh 23 tháng Chạp.'),
        ('Phấn hoa lily dính áo phải làm sao?', 'Không chà ngay bằng tay hay nước vì phấn sẽ loang. Gỡ nhẹ bằng băng keo hoặc chổi khô trước, rồi mới giặt.'),
    ],
    sources=[
        ('Nhân Dân – Làng hoa hối hả vào vụ Tết (01/2026)', 'https://nhandan.vn/lang-hoa-hoi-ha-vao-vu-tet-post935849.html'),
        ('Thanh tra – Đà Lạt: Nông dân tất bật chăm sóc vụ hoa Tết Ất Tỵ 2025 (11/2024)', 'https://thanhtra.com.vn/an-sinh-AFA9C5670/da-lat-nong-dan-tat-bat-cham-soc-vu-hoa-tet-at-ty-2025-0d8a17cb7.html'),
        ('VTC News – Đà Lạt vào mùa hoa Tết (01/2026)', 'https://vtcnews.vn/da-lat-vao-mua-hoa-tet-ar996860.html'),
        ('Mississippi State University Extension – L.A. Hybrid Lilies for the Farmer Florist (P3818)', 'https://extension.msstate.edu/sites/default/files/publications/P3818_web.pdf'),
        ('ASPCA – Which Lilies Are Toxic to Pets?', 'https://aspca.org/news/which-lilies-are-toxic-pets'),
    ],
    related=[('Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào', '/hoa-tet-da-lat-2027/'),
             ('Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn', '/cach-chon-hoa-tuoi-lau/'),
             ('Hoa cúc Đà Lạt: các loại cúc, cách chọn và chăm', '/hoa-cuc-da-lat/')],
)

if __name__ == '__main__':
    print(build_article(A))
    print('sitemap:', refresh_sitemap())
    print('links:', check_links())
