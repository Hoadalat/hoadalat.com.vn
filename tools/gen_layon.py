from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='hoa-lay-on-da-lat',
    date='2026-12-19',
    title='Hoa lay ơn Đà Lạt: cách chọn, chăm sóc và lưu ý chưng Tết',
    desc='Hoa lay ơn Đà Lạt: vùng trồng Hiệp Thạnh, các màu phổ biến, cách chọn cành theo số nụ, cắm bình cho nở hết, xử lý cong ngọn và lưu ý khi mua sỉ dịp Tết.',
    h1='Hoa lay ơn Đà Lạt: cách chọn, chăm sóc và những lưu ý để chưng Tết đẹp, bền',
    lede='Lay ơn (còn gọi là hoa dơn, hoa kiếm, tên khoa học <em>Gladiolus</em>) là loại hoa “quốc dân” của ngày Tết, nhất là ở miền Bắc và miền Trung. Một cành lay ơn đẹp có thể chưng cả tuần nếu bạn <strong>chọn đúng độ nụ</strong>, <strong>cắm đúng cách</strong> và biết <strong>giữ cho ngọn không cong</strong>. Bài này gom những điều cần biết khi mua, chưng và mua sỉ lay ơn Đà Lạt – Lâm Đồng.',
    sections=[
        ('dac-diem', 'Lay ơn Lâm Đồng: vùng trồng và mùa vụ', '''
<p>Lay ơn gắn với lịch sử nghề hoa Đà Lạt: tư liệu ở Nhà văn hóa làng hoa Hà Đông ghi lại việc ông Ngô Văn Ngôn mang 2.000 củ lay ơn đầu tiên vào Đà Lạt, theo Tuổi Trẻ (2/2026). Ngày nay, vùng lay ơn lớn nhất tỉnh nằm ở <strong>xã Hiệp Thạnh</strong> (gồm khu Hiệp An cũ, dưới chân đèo Prenn), được báo chí gọi là “thủ phủ lay ơn”. Theo báo Thanh tra (3/2026), Lâm Đồng được xem là vùng trồng lay ơn lớn nhất cả nước, với hàng trăm ha tập trung ở Hiệp Thạnh.</p>
<p>Lay ơn trồng bằng củ. Vụ Tết là vụ quan trọng nhất; nhà vườn phải tính ngày xuống củ sao cho hoa trổ đúng những ngày cuối tháng Chạp. Đây là loại hoa rất “nhạy thời tiết”:</p>
<ul>
<li>Theo VnExpress, có năm đợt lạnh kéo dài trước Tết làm nhiều vườn lay ơn ở Hiệp An không nở kịp, sau Tết mới bung hoa và gần như không bán được.</li>
<li>Theo báo Thanh tra (3/2026), một vườn lay ơn khoảng 1.000 m² ở phường Xuân Hương – Đà Lạt nở trễ cữ sau Tết 2026, thương lái không mua nữa, nhưng lại thành điểm chụp ảnh hút khách.</li>
</ul>
<p>Giá lay ơn biến động rất mạnh theo năm. Ví dụ, VnBusiness ghi nhận có thời điểm cận Tết giá lay ơn tại vựa ở Hiệp An chỉ khoảng 1.800 đồng/cây, bằng hơn một nửa năm trước đó. Vì vậy bài này không đưa giá cố định – hãy hỏi giá theo ngày khi mua.</p>
<div class="note">Tết Nguyên đán 2027 rơi vào ngày 6/2/2027. Lay ơn chưng Tết thường được mua khoảng 23–28 tháng Chạp, tức khoảng cuối tháng 1 đến đầu tháng 2/2027.</div>'''),
        ('mau-sac', 'Các màu và loại lay ơn thường gặp', '''
<table>
<tr><th>Màu/loại</th><th>Đặc điểm</th><th>Hay dùng</th></tr>
<tr><td>Đỏ (đỏ tươi, đỏ đô)</td><td>Màu truyền thống, rất được ưa chuộng ở miền Bắc, miền Trung</td><td>Chưng Tết, bàn thờ, khai trương</td></tr>
<tr><td>Hồng (hồng phấn, hồng sen)</td><td>Dịu, hợp phòng khách</td><td>Chưng Tết, tặng</td></tr>
<tr><td>Vàng</td><td>Sáng, tượng trưng may mắn</td><td>Bàn thờ, phối với đỏ</td></tr>
<tr><td>Trắng</td><td>Thanh, trang nhã</td><td>Lễ, đám cưới, bình phối nhiều màu</td></tr>
<tr><td>Tím, cam, màu viền (2 màu)</td><td>Lạ mắt, số lượng ít hơn</td><td>Bình trang trí, cắm nghệ thuật</td></tr>
<tr><td>Lay ơn cánh nhỏ (mini)</td><td>Cành ngắn, bông nhỏ</td><td>Bình nhỏ, bó hoa</td></tr>
</table>
<p>Theo Báo Lâm Đồng, lay ơn Hiệp Thạnh nổi tiếng với các sắc đỏ thắm, hồng – đúng hai màu được khách miền Bắc, miền Trung chuộng nhất dịp Tết. Tên giống ở chợ thường gọi theo màu, ít khi gọi tên giống cụ thể.</p>'''),
        ('chon-hoa', 'Cách chọn hoa lay ơn', '''
<h3>Nhìn nụ và độ nở</h3>
<ul>
<li><strong>Chưng lâu (mua trước vài ngày):</strong> chọn cành mà 1–2 nụ dưới cùng đã lên màu, hé nhẹ, các nụ phía trên còn xanh, căng mẩy. Lay ơn nở từ dưới lên trên, mỗi ngày thêm vài bông.</li>
<li><strong>Cần đẹp ngay (chưng trong ngày, sự kiện):</strong> chọn cành đã nở 3–4 bông dưới.</li>
<li><strong>Tránh:</strong> cành đã nở quá nửa (sẽ nhanh tàn), cành mà nụ dưới đã héo, cành có nụ quắt, khô đầu – những nụ này thường không nở.</li>
</ul>
<h3>Nhìn cành, lá</h3>
<ul>
<li>Cành thẳng, to, cứng, cầm lên không oặt. Cành càng dài, nụ càng nhiều thì càng là hàng loại 1.</li>
<li>Lá xanh đậm, không dập, không đốm vàng hay nâu.</li>
<li>Gốc cắt còn tươi, không thâm, không có mùi.</li>
</ul>
<h3>Chọn theo mục đích</h3>
<ul>
<li><strong>Bàn thờ, bình cao:</strong> cành dài, thẳng, một màu đỏ hoặc vàng.</li>
<li><strong>Phòng khách:</strong> hồng, trắng, hoặc phối 2–3 màu; cành vừa phải để cân với bình.</li>
<li><strong>Bình thấp, bó hoa:</strong> lay ơn mini hoặc cắt ngắn cành thường, phối cùng cúc, cát tường.</li>
</ul>
<h3>Mua sỉ lay ơn</h3>
<ul>
<li>Hỏi rõ: màu, chiều dài cành, số nụ, số cành mỗi bó và cách đóng thùng.</li>
<li>Hỏi ngày cắt và độ nụ khi giao: hàng đi xa (ra Bắc, miền Trung) nên lấy nụ chặt hơn hàng bán tại chỗ.</li>
<li>Kiểm tra ngẫu nhiên vài bó trong thùng: cành có đồng đều không, có cành gãy ngọn, cong ngọn không.</li>
</ul>'''),
        ('cham-soc', 'Cách cắm và chăm lay ơn cho nở hết', '''
<ol>
<li><strong>Mở giấy gói ngay</strong> khi mang về, tỉa bớt lá ở phần gốc sẽ ngâm nước (giữ lại vài lá phía trên cho cành đẹp).</li>
<li><strong>Cắt xiên gốc 3–5 cm</strong> bằng dao sắc, cắt trong nước hoặc cắm ngay vào bình. Không dùng kéo cùn làm dập ống dẫn nước.</li>
<li><strong>Bình cao và nặng:</strong> lay ơn cành dài, khi nở nặng ngọn nên rất dễ đổ. Bình nên cao khoảng 1/3–1/2 chiều dài cành, đáy rộng hoặc có sỏi chặn.</li>
<li><strong>Nước sạch, ngập khoảng 1/3 cành.</strong> Có gói dưỡng hoa thì pha theo hướng dẫn: đường trong dưỡng chất giúp các nụ phía trên nở được.</li>
<li><strong>Thay nước và cắt lại gốc 2 ngày một lần,</strong> rửa bình để không có nhớt.</li>
<li><strong>Ngắt bông tàn</strong> phía dưới để cành gọn và nước dồn lên các nụ trên.</li>
<li><strong>Bẻ bớt 1–2 nụ ngọn rất nhỏ</strong> nếu muốn các bông còn lại to và nở đều hơn (nhiều người chơi hoa làm cách này; nụ ngọn quá nhỏ thường không nở trong bình).</li>
<li>Đặt bình nơi mát, tránh nắng chiếu trực tiếp, tránh quạt thổi thẳng, xa trái cây chín.</li>
</ol>
<h3>Giữ cho ngọn lay ơn không cong</h3>
<p>Lay ơn có tính hướng sáng và hướng lên trên: nếu nằm ngang lâu (lúc vận chuyển) hoặc đặt cạnh cửa sổ, ngọn sẽ uốn cong lên phía ánh sáng. Để cành thẳng:</p>
<ul>
<li>Khi vận chuyển, giữ hoa <strong>đứng thẳng</strong> càng nhiều càng tốt; nếu phải nằm, đừng để quá lâu.</li>
<li>Về nhà, cắm thẳng đứng ngay, có thể bó lỏng cả bó bằng giấy báo vài giờ cho cành “đứng” lại.</li>
<li>Xoay bình mỗi ngày nếu bình đặt gần nguồn sáng một phía.</li>
</ul>
<h3>Muốn lay ơn nở nhanh hoặc nở chậm</h3>
<ul>
<li><strong>Nở nhanh hơn:</strong> để phòng ấm, nhiều ánh sáng, dùng nước hơi ấm (không nóng) và dưỡng chất có đường.</li>
<li><strong>Nở chậm lại:</strong> để nơi mát, ít ánh sáng; ban đêm có thể bó giấy báo và đặt chỗ mát nhất trong nhà.</li>
</ul>'''),
        ('luu-y', 'Lưu ý về hoa lay ơn', '''
<ul>
<li><strong>Mua đúng thời điểm:</strong> lay ơn nở khá nhanh khi về chỗ ấm (TP.HCM, miền Tây). Ở nơi nóng, mua nụ chặt hơn và chỉ trước khoảng 3–4 ngày.</li>
<li><strong>Không cắm chung với hoa đã tàn</strong> hay để gần mâm ngũ quả chín: khí ethylene làm nụ khó nở, bông mau héo.</li>
<li><strong>Cành đổ, gãy ngọn:</strong> nguyên nhân hay gặp là bình quá nhẹ hoặc nước quá ít. Thêm sỏi, đổ thêm nước, buộc nhẹ bó hoa vào thân bình nếu cần.</li>
<li><strong>Nụ không nở:</strong> thường do mua cành quá non, thiếu nước, nước bẩn hoặc phòng quá lạnh, quá tối.</li>
<li><strong>Vàng lá, thối gốc:</strong> do lá ngâm trong nước hoặc không thay nước. Tỉa lá phần gốc và thay nước đều.</li>
<li><strong>An toàn:</strong> củ lay ơn có thể gây kích ứng tiêu hóa nếu vật nuôi gặm phải; hoa cắt cành thì ít rủi ro hơn, nhưng vẫn nên để xa tầm với của thú cưng hay nhai cây.</li>
</ul>'''),
        ('van-chuyen', 'Vận chuyển lay ơn đi xa', '''
<p>Phần lớn lay ơn Lâm Đồng được xe tải, xe đông lạnh chở ra miền Trung, miền Bắc dịp Tết. Theo Báo Lâm Đồng, mỗi mùa Tết xe container đông lạnh và xe tải nối đuôi nhau vào vùng lay ơn Hiệp Thạnh để lấy hàng. Nếu bạn tự mang hoặc gửi xe:</p>
<ol>
<li>Chọn cành <strong>nụ chặt</strong>: chỉ 1 nụ dưới hé màu hoặc chưa hé.</li>
<li>Bó chặt từng bó, bọc giấy báo hoặc bao nilon có lỗ thoáng, bọc kỹ phần ngọn để không gãy.</li>
<li>Giữ mát; tránh để hoa trong cốp xe bị nắng chiếu hoặc gần động cơ.</li>
<li>Về tới nơi: cắt lại gốc, cắm thẳng đứng vào nước sạch, để chỗ mát vài giờ cho cành hút nước trước khi cắm bình trang trí.</li>
</ol>
<p>Xem thêm hướng dẫn chung trong bài <a href="/cach-chon-hoa-tuoi-lau/">Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn</a>.</p>'''),
        ('phoi-hoa', 'Phối lay ơn với hoa khác', '''
<ul>
<li><strong>Lay ơn + cúc:</strong> bình Tết truyền thống: lay ơn đỏ làm cành cao, cúc vàng làm phần thân bình. Xem <a href="/hoa-cuc-da-lat/">bài hoa cúc Đà Lạt</a>.</li>
<li><strong>Lay ơn + lily:</strong> sang trọng, hợp phòng khách rộng; chú ý tỉa nhị lily.</li>
<li><strong>Lay ơn + lá phụ:</strong> lá dương xỉ, lá bạc, cành thông giúp bình đỡ “trống” phía dưới.</li>
<li>Bình nhiều màu: chọn 2–3 màu cùng tông (đỏ – hồng – trắng hoặc vàng – cam) cho hài hòa.</li>
</ul>
<p>Muốn chọn đủ hoa cho mùa Tết, xem bài <a href="/hoa-tet-da-lat-2027/">Hoa Tết Đà Lạt 2027</a>.</p>'''),
    ],
    faq=[
        ('Lay ơn Đà Lạt trồng nhiều nhất ở đâu?', 'Vùng lay ơn lớn nhất Lâm Đồng là xã Hiệp Thạnh (gồm khu Hiệp An cũ, dưới chân đèo Prenn), thường được gọi là thủ phủ lay ơn với hàng trăm ha.'),
        ('Nên mua lay ơn nụ hay nở để chưng Tết?', 'Chưng lâu thì chọn cành có 1–2 nụ dưới cùng hé màu, các nụ trên còn xanh căng; cần đẹp ngay thì chọn cành đã nở 3–4 bông dưới.'),
        ('Làm sao để lay ơn nở hết các nụ?', 'Cắt xiên gốc, cắm bình nước sạch có dưỡng chất, thay nước và cắt gốc 2 ngày một lần, ngắt bông tàn, để nơi thoáng sáng nhưng không nắng gắt và xa trái cây chín.'),
        ('Vì sao ngọn lay ơn bị cong?', 'Lay ơn có xu hướng uốn ngọn về phía ánh sáng và hướng lên khi bị đặt nằm ngang. Hãy giữ hoa đứng thẳng khi vận chuyển, cắm thẳng ngay khi về và xoay bình mỗi ngày.'),
        ('Lay ơn chưng được bao lâu?', 'Thường khoảng 7–10 ngày tùy độ nụ lúc mua, nhiệt độ phòng và cách chăm. Ở nơi nóng, hoa nở và tàn nhanh hơn.'),
        ('Mua lay ơn sỉ cần hỏi gì?', 'Hỏi màu, chiều dài cành, số nụ, số cành mỗi bó, ngày cắt, độ nụ khi giao và cách đóng thùng; kiểm tra ngẫu nhiên vài bó trước khi nhận.'),
    ],
    sources=[
        ('Báo Lâm Đồng – Mang hương sắc xứ ngàn hoa vào hồn Tết Việt (2/2026)', 'https://baolamdong.vn/mang-huong-sac-xu-ngan-hoa-vao-hon-tet-viet-423655.html'),
        ('Thanh tra – Vườn hoa lay ơn "lỡ hẹn" dịp Tết bỗng thành điểm hút du khách (3/2026)', 'https://thanhtra.com.vn/tieu-dung-AA9F50895/lam-dong-vuon-hoa-lay-on-lo-hen-dip-tet-bong-tro-thanh-diem-hut-du-khach-fd5a206a9.html'),
        ('Tuổi Trẻ – Hoa Đà Lạt: từ 35 lưu dân Hà thành đến vựa hoa châu Á (2/2026)', 'https://tuoitre.vn/hoa-da-lat-tu-35-luu-dan-ha-thanh-den-vua-hoa-chau-a-20260219102222009.htm'),
        ('VnExpress – Hoa lay ơn bỏ cho bò ăn', 'https://vnexpress.net/hoa-lay-on-bo-cho-bo-an-2949116.html'),
        ('VnBusiness – Sức mua chậm, giá hoa giảm mạnh', 'https://vnbusiness.vn/suc-mua-cham-gia-hoa-giam-manh-thu-phu-hoa-tet-lon-nhat-ca-nuoc-lo-mat-tet.html'),
        ('Nhân Dân – Nhà vườn lo lắng khi hoa địa lan nở sớm (vụ Tết 2026, các loại hoa chủ lực)', 'https://nhandan.vn/nha-vuon-lo-lang-khi-hoa-dia-lan-no-som-post938642.html'),
    ],
    related=[('Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào', '/hoa-tet-da-lat-2027/'),
             ('Hoa cúc Đà Lạt: các loại cúc, cách chọn và chăm', '/hoa-cuc-da-lat/'),
             ('Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn', '/cach-chon-hoa-tuoi-lau/')],
)

if __name__ == '__main__':
    print(build_article(A))
