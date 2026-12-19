from article import build_article
A = dict(
    slug='lang-hoa-da-lat',
    date='2026-12-19',
    title='Làng hoa Đà Lạt: Thái Phiên, Vạn Thành, Hà Đông trồng hoa gì',
    desc='Các làng hoa Đà Lạt: Hà Đông lâu đời nhất, Thái Phiên, Vạn Thành, vùng lay ơn Hiệp Thạnh, hồng Lang Biang; mỗi nơi trồng gì, mùa đẹp, lưu ý khi ghé.',
    h1='Làng hoa Đà Lạt: Hà Đông, Thái Phiên, Vạn Thành và các vùng hoa trồng gì',
    lede='Phần lớn hoa Đà Lạt không đến từ những cánh đồng hoa chụp ảnh, mà từ các làng hoa với hàng nghìn mái nhà kính. Mỗi làng có lịch sử, thế mạnh riêng: làng thì chuyên cúc, làng chuyên ly, cát tường, nơi chuyên lay ơn hay hồng. Bài này giới thiệu các làng hoa chính, mỗi nơi trồng gì và những điều nên biết khi ghé thăm hoặc mua hoa tại vườn.',
    sections=[
        ('lich-su', 'Đôi nét lịch sử nghề hoa Đà Lạt', '''
<p>Theo báo Pháp luật Việt Nam, nghề trồng hoa ở Đà Lạt hình thành năm 1938, khi ông Hoàng Trọng Phu mộ dân từ tỉnh Hà Đông (Bắc bộ) vào Đà Lạt lập ấp Hà Đông để trồng rau, hoa cung cấp cho thành phố. Tuổi Trẻ (2/2026) kể rằng tư liệu ở Nhà văn hóa làng hoa Hà Đông còn ghi lại việc ông Ngô Văn Ngôn mang 2.000 củ lay ơn đầu tiên vào Đà Lạt.</p>
<p>Bước ngoặt lớn đến vào thập niên 1990 khi các nhà đầu tư nước ngoài đến thuê đất trồng hoa xuất khẩu (VnExpress), mang theo giống mới, nhà kính và kỹ thuật hiện đại. Ngày nay, Lâm Đồng có khoảng 12.610 ha trồng hoa, sản lượng ước khoảng 5,18 tỷ cành (Báo Lâm Đồng, 12/2026).</p>'''),
        ('cac-lang', 'Các làng hoa và vùng hoa chính', '''
<table>
<tr><th>Làng / vùng</th><th>Vị trí (sau sáp nhập 2025)</th><th>Thế mạnh</th></tr>
<tr><td>Làng hoa Hà Đông</td><td>Đà Lạt</td><td>Làng hoa lâu đời nhất; xưa cúc, huệ, lay ơn; nay thêm ly, phong lan, địa lan, hồng, cúc Nhật, baby</td></tr>
<tr><td>Làng hoa Thái Phiên</td><td>Phường Lâm Viên – Đà Lạt</td><td>Vùng nhà kính dày đặc; cúc, ly (lily) quanh năm và vụ Tết</td></tr>
<tr><td>Làng hoa Vạn Thành</td><td>Phường Cam Ly – Đà Lạt</td><td>Một trong những làng hoa lớn nhất; hồng, cẩm chướng, ly, cát tường, đồng tiền, sen đá</td></tr>
<tr><td>Vùng lay ơn Hiệp Thạnh</td><td>Xã Hiệp Thạnh (gồm Hiệp An cũ)</td><td>“Thủ phủ lay ơn”, hàng trăm ha</td></tr>
<tr><td>Vùng hồng Lang Biang</td><td>Phường Lang Biang – Đà Lạt</td><td>“Thủ phủ hoa hồng” của Lâm Đồng</td></tr>
<tr><td>Vùng lan</td><td>D’ran, Lâm Hà, Đơn Dương, Di Linh</td><td>Lan hồ điệp, lan vũ nữ, địa lan</td></tr>
<tr><td>Vùng hồng môn</td><td>Bảo Lộc, Di Linh</td><td>Hồng môn</td></tr>
</table>'''),
        ('thai-phien', 'Làng hoa Thái Phiên', '''
<p>Thái Phiên là vùng hoa tiêu biểu về mức độ ứng dụng nhà kính. Theo Báo Mới (dẫn báo địa phương), trong khoảng 430 ha đất canh tác của làng, trên 360 ha là nhà kính. Làng nổi tiếng với hoa cúc và đặc biệt là hoa ly: Nhân Dân và VTC News (1/2026) đều ghi nhận nhà vườn Thái Phiên chăm hoa ly cho Tết 2026. VnBusiness gọi Thái Phiên là vựa hoa lớn nhất Đà Lạt.</p>'''),
        ('van-thanh', 'Làng hoa Vạn Thành', '''
<p>Theo VnExpress, làng hoa Vạn Thành do cư dân gốc Hà Nam di cư lập nên, cách trung tâm khoảng 3 km, nằm gần thác Cam Ly; trước là vùng rau, từ đầu thập niên 1990 chuyển sang trồng hoa khi doanh nghiệp nước ngoài vào thuê đất. VnExpress cho biết diện tích nông nghiệp của làng khoảng 170 ha, trong đó khoảng 95% làm nhà kính. Làng trồng nhiều hồng, cẩm chướng, ly; nhà vườn Vạn Thành còn chuyên ly, cát tường, đồng tiền (theo báo Pháp Luật TP.HCM) và sen đá (theo Báo Lâm Đồng, VOH).</p>
<p>Một số khu vườn ở Vạn Thành mở cửa đón khách tham quan, có thu vé.</p>'''),
        ('ha-dong', 'Làng hoa Hà Đông', '''
<p>Là làng hoa đầu tiên của Đà Lạt, Hà Đông vẫn giữ nhiều dấu ấn của người miền Bắc như kiến trúc vườn, ao và giọng nói Hà Nội (theo VnExpress). Từ những loại hoa truyền thống như cúc, huệ, lay ơn, nay làng có thêm ly, phong lan, địa lan, hồng, cúc Nhật, baby. Nhà văn hóa làng hoa Hà Đông lưu giữ nhiều tư liệu về những người khai hoang lập làng.</p>'''),
        ('ghe-lang', 'Ghé làng hoa và mua hoa tại vườn: lưu ý', '''
<ul>
<li><strong>Nhà kính là nơi sản xuất:</strong> chỉ vào khi được chủ vườn đồng ý; nhiều vườn không cho khách vào để tránh lây bệnh cho cây.</li>
<li><strong>Không tự ý hái, chạm vào hoa</strong>; hoa cắt cành rất dễ dập.</li>
<li><strong>Mua tại vườn:</strong> hỏi trước nhà vườn có bán lẻ không; nhiều vườn chỉ bán sỉ cho thương lái.</li>
<li><strong>Mùa đẹp nhất:</strong> khoảng tháng 11 – 1, khi nhà vườn vào vụ hoa Tết.</li>
<li><strong>Đường làng hẹp:</strong> đi xe máy hoặc xe nhỏ, giữ trật tự, không đỗ xe chắn lối nhà vườn.</li>
</ul>
<p>Xem thêm: <a href="/cho-hoa-da-lat/">Chợ hoa Đà Lạt</a>, <a href="/mua-hoa-da-lat-si/">Mua hoa Đà Lạt sỉ</a>, <a href="/lich-hoa-da-lat-theo-thang/">Lịch hoa theo tháng</a>.</p>'''),
    ],
    faq=[
        ('Làng hoa nào lâu đời nhất Đà Lạt?', 'Làng hoa Hà Đông, hình thành từ năm 1938 khi người dân từ tỉnh Hà Đông được mộ vào Đà Lạt trồng rau, hoa.'),
        ('Làng hoa Thái Phiên trồng hoa gì?', 'Thái Phiên nổi tiếng với hoa cúc và hoa ly (lily), phần lớn diện tích là nhà kính.'),
        ('Làng hoa Vạn Thành ở đâu?', 'Vạn Thành thuộc phường Cam Ly – Đà Lạt, cách trung tâm khoảng 3 km, gần thác Cam Ly.'),
        ('Vùng trồng lay ơn lớn nhất Lâm Đồng ở đâu?', 'Xã Hiệp Thạnh (gồm Hiệp An cũ), dưới chân đèo Prenn, được gọi là thủ phủ lay ơn.'),
        ('Có được vào nhà kính làng hoa tham quan không?', 'Chỉ khi chủ vườn đồng ý; nhà kính là nơi sản xuất, nhiều vườn hạn chế khách để tránh lây bệnh cho cây.'),
        ('Mua hoa tại làng hoa có rẻ hơn chợ không?', 'Có thể, nhưng nhiều vườn chỉ bán sỉ cho thương lái; hỏi trước nhà vườn có bán lẻ không.'),
    ],
    sources=[
        ('Pháp luật Việt Nam – Mùa xuân ở thành phố hoa', 'https://baophapluat.vn/mua-xuan-o-thanh-pho-hoa-post128196.html'),
        ('Tuổi Trẻ – Hoa Đà Lạt: từ 35 lưu dân Hà thành đến vựa hoa châu Á (2/2026)', 'https://tuoitre.vn/hoa-da-lat-tu-35-luu-dan-ha-thanh-den-vua-hoa-chau-a-20260219102222009.htm'),
        ('VnExpress – Ba làng hoa nổi tiếng Đà Lạt', 'https://vnexpress.net/ba-lang-hoa-noi-tieng-da-lat-2919943.html'),
        ('VnExpress – Làng trồng hoa sắm ôtô đi làm vườn', 'https://vnexpress.net/lang-trong-hoa-sam-oto-di-lam-vuon-2285896.html'),
        ('Báo Mới – Những thế hệ trồng hoa ở làng hoa (Thái Phiên)', 'https://baomoi.com/nhung-the-he-trong-hoa-o-lang-hoa-c33337776.epi'),
        ('Nhân Dân – Làng hoa hối hả vào vụ Tết (1/2026)', 'https://nhandan.vn/lang-hoa-hoi-ha-vao-vu-tet-post935849.html'),
        ('Tiền Phong – Hoa hồng ở phường Lang Biang', 'https://tienphong.vn/chia-khoa-giam-ngheo-ben-vung-tren-cao-nguyen-lang-biang-post1807472.html'),
    ],
    related=[('Chợ hoa Đà Lạt', '/cho-hoa-da-lat/'), ('Hoa lay ơn Đà Lạt', '/hoa-lay-on-da-lat/'), ('Hoa lily Đà Lạt', '/hoa-lily-da-lat/')],
)
