from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='hoa-tet-da-lat-2027',
    date='2026-12-13',
    title='Hoa Tết Đà Lạt 2027: chọn hoa, lịch đặt và cách chưng lâu',
    desc='Hoa Tết Đà Lạt 2027 (Tết Đinh Mùi, mùng 1 là 6/2/2027): các loại hoa chủ lực, nên đặt hoa khi nào, cách chọn và giữ hoa tươi suốt Tết.',
    h1='Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào, chưng sao cho lâu',
    lede='Tết Đinh Mùi 2027 rơi vào <strong>thứ Bảy, 6/2/2027</strong>. Năm nay không có ngày 30 Tết: 29 tháng Chạp (5/2/2027) là ngày tất niên. Bài này giúp bạn chọn đúng loại hoa Đà Lạt cho từng nhu cầu, biết nên đặt hoa vào lúc nào và giữ hoa đẹp đến hết mùng.',
    sections=[
        ('moc-thoi-gian', 'Các mốc thời gian Tết Đinh Mùi 2027', '''
<table><tr><th>Âm lịch</th><th>Dương lịch</th><th>Gợi ý về hoa</th></tr>
<tr><td>23 tháng Chạp (ông Công, ông Táo)</td><td>Thứ Bảy 30/1/2027</td><td>Hoa cúng ông Táo; hoa chậu mua sớm nên mang về từ giai đoạn này</td></tr>
<tr><td>26 – 28 tháng Chạp</td><td>2 – 4/2/2027</td><td>Lúc đẹp để mua hoa cắt cành chưng Tết (lay ơn, cúc, lily)</td></tr>
<tr><td>29 tháng Chạp (tất niên)</td><td>Thứ Sáu 5/2/2027</td><td>Ngày cuối năm; năm nay không có 30 Tết</td></tr>
<tr><td>Mùng 1 Tết Đinh Mùi</td><td>Thứ Bảy 6/2/2027</td><td>—</td></tr>
</table>
<p>Cột “gợi ý” là kinh nghiệm chung để hoa đẹp đúng dịp, không phải quy định. Hoa cắt cành mua quá sớm dễ tàn trước Tết; hoa chậu thì mua sớm hơn được.</p>'''),
        ('loai-hoa', 'Các loại hoa Tết chủ lực của Đà Lạt', '''
<p>Mỗi vụ Tết, nhà vườn Lâm Đồng tập trung vào một số loại hoa chủ lực. Với Tết 2026, tỉnh có khoảng <strong>4.000 ha hoa phục vụ Tết, sản lượng khoảng 1,6 tỷ cành</strong>, chủ yếu là lay ơn, lan hồ điệp, địa lan, lily, cúc và đồng tiền. Cuối tháng 11/2026, các vùng hoa trọng điểm đã tăng tốc sản xuất cho Festival Hoa Đà Lạt (khai mạc 20/12/2026) và vụ Tết Đinh Mùi 2027.</p>
<h3>Hoa cắt cành</h3>
<ul>
<li><strong>Lay ơn:</strong> hoa quen thuộc trên bàn thờ ngày Tết. Chọn cành có vài nụ dưới đã hé màu, các nụ trên còn xanh để hoa nở dần.</li>
<li><strong>Cúc:</strong> loại hoa trồng nhiều nhất ở Đà Lạt (cúc lưới, cúc mai cam, cúc chùm…), bền, giá dễ chịu, hợp cắm bình lâu ngày.</li>
<li><strong>Lily (ly):</strong> thơm, sang, được chuộng dịp Tết. Mua khi nụ còn khép hoặc vừa hé một bông.</li>
<li><strong>Đồng tiền, cẩm chướng, cát tường:</strong> nhiều màu, dùng cắm bình phối với lay ơn hoặc lily.</li>
</ul>
<h3>Hoa chậu</h3>
<ul>
<li><strong>Lan hồ điệp:</strong> hoa chậu cao cấp. Đầu tháng 2/2026, Lâm Đồng có khoảng 80 ha lan hồ điệp, sản lượng khoảng 16 triệu chậu/năm.</li>
<li><strong>Địa lan:</strong> hoa Tết truyền thống, nhưng phụ thuộc thời tiết. Trước Tết 2026, nhiều vườn địa lan ở Lâm Đồng bị nở sớm hơn khoảng một tháng do chênh lệch nhiệt độ ngày đêm lớn, làm nguồn hàng đẹp đúng Tết ít hơn.</li>
<li><strong>Hoa chậu nhỏ:</strong> cúc chậu, lily chậu, hoa chậu mini nhiều màu – hợp làm quà biếu và trang trí bàn làm việc.</li>
</ul>'''),
        ('dat-hoa', 'Nên đặt hoa Tết Đà Lạt khi nào?', '''
<ul>
<li><strong>Hoa chậu (lan hồ điệp, địa lan):</strong> nên chọn và đặt sớm, khi còn nhiều lựa chọn. Hỏi người bán độ nở hiện tại và dự kiến – địa lan có năm nở sớm hơn Tết.</li>
<li><strong>Hoa cắt cành mua lẻ:</strong> mua khoảng 26 – 28 tháng Chạp (2 – 4/2/2027) là vừa, chọn hoa còn nụ để chưng qua mùng.</li>
<li><strong>Shop hoa lấy sỉ:</strong> chốt số lượng, loại, độ nở và lịch giao với vựa càng sớm càng tốt; xác nhận lại trước ngày xe chạy vì giá và nguồn hàng sát Tết thay đổi rất nhanh.</li>
</ul>
<p class="note">Nhà vườn Đà Lạt mấy năm gần đây thường rải lịch trồng, không dồn hết vào một đợt Tết để tránh rủi ro thời tiết và giá. Vì vậy hoa đẹp có cả trước và sau Tết, không chỉ những ngày cận Tết.</p>'''),
        ('gia-tham-khao', 'Giá hoa Tết tham khảo (từ mùa Tết 2026)', '''
<p>Giá Tết 2027 chưa có số liệu tin cậy. Dưới đây là mức báo chí ghi nhận ở mùa Tết 2026 để bạn hình dung – giá thực tế năm nay có thể khác:</p>
<table><tr><th>Loại hoa</th><th>Giá ghi nhận Tết 2026</th></tr>
<tr><td>Lan hồ điệp (bày bán tại Đà Lạt)</td><td>khoảng 200.000 đ/cành; 800.000 – 2 triệu đ/chậu</td></tr>
<tr><td>Địa lan trồng chậu</td><td>khoảng 300.000 – 500.000 đ/cành</td></tr>
<tr><td>Cúc lưới loại đẹp (giá dự kiến tại vườn)</td><td>khoảng 20.000 – 25.000 đ/bó</td></tr>
</table>
<p>Giá hoa sát Tết lên xuống từng ngày, nên hỏi giá trực tiếp trước khi đặt.</p>'''),
        ('cham-soc', 'Cách giữ hoa Tết tươi lâu', '''
<ul>
<li><strong>Hoa cắt cành:</strong> về nhà cắt vát gốc dưới vòi nước, tỉa hết lá ngập trong bình; thay nước, rửa bình 1–2 ngày một lần; để nơi thoáng mát, tránh nắng gắt và gió quạt thổi thẳng.</li>
<li><strong>Lay ơn:</strong> ngắt bỏ các bông dưới đã héo để nụ trên tiếp tục nở.</li>
<li><strong>Lily:</strong> nhẹ tay tỉa nhị phấn khi hoa vừa nở để phấn không rơi bám áo, khăn bàn.</li>
<li><strong>Lan hồ điệp:</strong> đặt nơi sáng nhưng tránh nắng trực tiếp, không tưới đẫm; chậu để thoáng, không đặt sát lò sưởi, máy lạnh thổi thẳng.</li>
<li><strong>Mang hoa từ Đà Lạt về:</strong> bó gọn, bọc giấy báo, để thùng có lỗ thoáng; không để hoa trong cốp xe nóng nhiều giờ.</li>
</ul>'''),
    ],
    faq=[
        ('Tết Nguyên đán 2027 là ngày nào dương lịch?', 'Mùng 1 Tết Đinh Mùi 2027 là thứ Bảy, ngày 6/2/2027. Năm nay tháng Chạp không có ngày 30, ngày 29 tháng Chạp (5/2/2027) là tất niên.'),
        ('Hoa Tết Đà Lạt có những loại nào?', 'Các loại chủ lực là lay ơn, cúc, lily, đồng tiền, cẩm chướng, cát tường và hoa chậu như lan hồ điệp, địa lan, hoa chậu mini.'),
        ('Nên mua hoa cắt cành chưng Tết vào ngày nào?', 'Thường khoảng 26 – 28 tháng Chạp (2 – 4/2/2027), chọn hoa còn nụ để hoa nở dần và chưng được qua mùng.'),
        ('Giá hoa Tết Đà Lạt 2027 bao nhiêu?', 'Hiện chưa có số liệu tin cậy cho Tết 2027. Mùa Tết 2026, lan hồ điệp tại Đà Lạt khoảng 800.000 – 2 triệu đồng/chậu và cúc lưới loại đẹp khoảng 20.000 – 25.000 đồng/bó tại vườn; giá năm nay có thể khác.'),
        ('Làm sao để hoa lay ơn nở hết bông?', 'Chọn cành có vài nụ dưới đã hé màu, cắt vát gốc, thay nước thường xuyên và ngắt các bông héo phía dưới để nụ trên tiếp tục nở.'),
    ],
    sources=[
        ('VTC News – Tết Nguyên đán 2027 là ngày nào dương lịch? (11/2026)', 'https://vtcnews.vn/tet-nguyen-dan-2027-la-ngay-nao-duong-lich-ar1053523.html'),
        ('CafeF – Còn bao nhiêu ngày nữa đến Tết Nguyên đán 2027? (12/2026)', 'https://cafef.vn/con-bao-nhieu-ngay-nua-den-tet-nguyen-dan-2027-188261201122023886.chn'),
        ('Báo Lâm Đồng – ngành hoa trước Festival và vụ Tết Đinh Mùi 2027 (11/2026)', 'https://baolamdong.vn/print/475667.html'),
        ('Nhân Dân – Nhà vườn lo lắng khi hoa địa lan nở sớm (Tết 2026)', 'https://nhandan.vn/nha-vuon-lo-lang-khi-hoa-dia-lan-no-som-post938642.html'),
        ('Báo Lâm Đồng – Lan hồ điệp Lâm Đồng giữ vững thị trường hoa Tết (2/2026)', 'https://baolamdong.vn/lan-ho-diep-lam-dong-giu-vung-thi-truong-hoa-tet-423629.html'),
        ('Nông nghiệp & Môi trường – Nông dân Lâm Đồng thận trọng vụ hoa Tết', 'https://nongnghiepmoitruong.vn/nong-dan-lam-dong-than-trong-vu-hoa-tet-d794090.html'),
        ('SGGP – Hoa Tết nườm nượp xuống phố Đà Lạt (Tết 2026)', 'https://www.sggp.org.vn/hoa-tet-nuom-nuop-xuong-pho-da-lat-post837601.html'),
    ],
    related=[('Nhãn hiệu chứng nhận “Hoa Đà Lạt”: là gì, ai được dùng', '/nhan-hieu-hoa-da-lat/'), ('Trang chủ: các loại hoa, làng hoa và nơi mua hoa Đà Lạt', '/')],
)

if __name__ == '__main__':
    print(build_article(A))
    print('sitemap:', refresh_sitemap())
    print('links:', check_links())
