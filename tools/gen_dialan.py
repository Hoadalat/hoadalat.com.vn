from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='dia-lan-da-lat',
    date='2026-12-19',
    title='Địa lan Đà Lạt: cách chọn chậu, chăm hoa bền và lưu ý mua Tết',
    desc='Địa lan (lan kiếm, đại lan) Đà Lạt: các dòng phổ biến, cách chọn cành nhiều nụ, chăm chậu địa lan chưng Tết bền lâu, xử lý nở sớm, rụng nụ và nuôi cây sau Tết.',
    h1='Địa lan Đà Lạt: cách chọn chậu đẹp, chăm hoa bền lâu và những lưu ý khi mua Tết',
    lede='Địa lan (còn gọi là lan kiếm, đại lan, tên khoa học thuộc chi <em>Cymbidium</em>) là “hoa Tết sang” của Đà Lạt: cành thẳng, nhiều bông dày, một số dòng có hương, và <strong>có thể chưng hơn một tháng</strong>. Nhưng địa lan cũng kén: nở sớm, nở muộn, rụng nụ là chuyện thường gặp. Bài này giúp bạn chọn đúng chậu, chăm đúng cách và hiểu vì sao giá địa lan chênh nhau nhiều đến thế.',
    sections=[
        ('dac-diem', 'Địa lan Đà Lạt: đặc điểm và mùa vụ', '''
<p>Địa lan là cây lan sống trên đất (khác với hồ điệp sống bám), lá dài dạng dải như lưỡi kiếm, mọc thành bụi từ các giả hành. Mỗi năm cây ra hoa một lần, nhiều dòng nở đúng dịp cuối đông – đầu xuân nên rất hợp chơi Tết. Khí hậu mát, chênh lệch ngày – đêm của Đà Lạt là điều kiện lý tưởng cho địa lan ra hoa.</p>
<p>Vì chỉ ra hoa một lần mỗi năm và phụ thuộc nhiều vào thời tiết, địa lan rủi ro cao với nhà vườn. Theo Nhân Dân, trước Tết Bính Ngọ 2026, tình trạng địa lan bung nở sớm hơn khoảng một tháng diễn ra phổ biến ở Lâm Đồng do thời tiết thất thường, chênh lệch nhiệt độ ngày – đêm lớn, khiến nguồn địa lan chậu đúng Tết ít hơn mọi năm; hoa nở sớm phải cắt cành bán với giá thấp. Báo Sài Gòn Giải Phóng cũng từng ghi nhận cảnh địa lan nở rộ khoảng 3 tuần trước cao điểm Tết.</p>
<p>Giá địa lan chênh lệch rất lớn theo dòng, số cành và thời điểm. Báo Lâm Đồng (2/2026) kể một cành lan Hoàng Hậu vàng vào tháng 11 âm lịch giá sỉ chỉ khoảng 60.000 đồng nhưng sát Tết có thể lên khoảng 500.000 đồng/chậu một cành; chậu nguyên bản 3–5 cành hoặc nhiều hơn có giá vài triệu đến hàng chục triệu đồng. Theo báo Thanh tra (2/2026), chậu ghép 3–7 cành có thể giá 3 đến hơn 5 triệu đồng, và dòng “socola nhung đen” có giá gần 1 triệu đồng/cành.</p>'''),
        ('cac-loai', 'Các dòng địa lan thường gặp', '''
<table>
<tr><th>Dòng/kiểu</th><th>Đặc điểm</th><th>Ghi chú khi mua</th></tr>
<tr><td>Hoàng Hậu (vàng)</td><td>Bông vàng, được nhắc đến nhiều trong vụ Tết Đà Lạt, có giống thơm</td><td>Giá tăng mạnh sát Tết</td></tr>
<tr><td>Địa lan màu đỏ, đỏ rượu, “socola”</td><td>Màu đậm, sang</td><td>Dòng màu lạ thường giá cao hơn</td></tr>
<tr><td>Địa lan trắng, xanh ngọc</td><td>Thanh nhã</td><td>Hợp phòng khách hiện đại</td></tr>
<tr><td>Địa lan hồng, cam</td><td>Tươi, vui mắt</td><td>Phổ biến, nhiều tầm giá</td></tr>
<tr><td>Chậu nguyên bản</td><td>Một bụi cây trồng lâu năm, ra nhiều cành tự nhiên</td><td>Giá cao, nuôi tiếp được nhiều năm</td></tr>
<tr><td>Chậu ghép</td><td>Nhiều cây/cành ghép lại cho đủ số cành</td><td>Đẹp nhanh, giá mềm hơn; sau Tết cây dễ yếu</td></tr>
<tr><td>Cành cắt</td><td>Cành địa lan cắt cắm bình</td><td>Rất bền trong bình, tiết kiệm</td></tr>
</table>
<p>Tên dòng địa lan ở chợ thường là tên thương mại do nhà vườn đặt; cùng một tên có thể là các giống khác nhau. Hãy nhìn hoa thật thay vì chỉ dựa vào tên.</p>'''),
        ('chon-hoa', 'Cách chọn chậu địa lan', '''
<h3>Cành và nụ</h3>
<ul>
<li><strong>Chưng đúng Tết:</strong> chọn cành đã nở khoảng 1/3–1/2 số bông từ dưới lên, phía trên còn nụ căng. Địa lan nở chậm và rất bền, nên cành nở khoảng một nửa vẫn chưng được lâu.</li>
<li><strong>Mua sớm (đầu tháng Chạp):</strong> chọn cành còn nụ nhiều hơn, chỉ vài bông dưới hé.</li>
<li><strong>Nụ:</strong> căng, xanh hoặc lên màu đều; tránh nụ vàng cuống, khô đầu.</li>
<li><strong>Cành:</strong> thẳng hoặc cong theo kiểu dáng mong muốn, có que đỡ chắc; bông xếp đều quanh cành.</li>
</ul>
<h3>Cây, lá và giá thể</h3>
<ul>
<li>Lá xanh, bóng, không vàng úa nhiều, không đốm đen hay khô đầu lá quá mức.</li>
<li>Gốc chắc, cầm cây không lung lay (lung lay là dấu hiệu cây mới ghép hoặc rễ yếu).</li>
<li>Hỏi người bán chậu là nguyên bản hay ghép; nếu muốn nuôi tiếp nhiều năm, chọn nguyên bản.</li>
</ul>
<h3>Chọn theo mục đích</h3>
<ul>
<li><strong>Phòng khách lớn:</strong> chậu 5–10 cành, màu vàng, đỏ.</li>
<li><strong>Quà biếu:</strong> chậu 3–5 cành dáng gọn, kèm chậu sứ đẹp.</li>
<li><strong>Tiết kiệm:</strong> mua cành cắt cắm bình – vẫn đẹp và bền vài tuần.</li>
</ul>
<h3>Mua sỉ địa lan</h3>
<ul>
<li>Hỏi rõ dòng, màu, số bông mỗi cành, chiều dài cành, độ nở khi giao.</li>
<li>Cành cắt đi xa cần đầu gốc có ống nước, bông được bọc lưới hoặc giấy mềm.</li>
<li>Thỏa thuận trước về hàng nở sớm, rụng nụ khi nhận.</li>
</ul>'''),
        ('cham-soc', 'Cách chăm địa lan trong thời gian chưng', '''
<ul>
<li><strong>Tưới:</strong> địa lan ưa ẩm hơn hồ điệp nhưng vẫn không chịu úng. Khi giá thể mặt trên khô thì tưới đẫm và để nước thoát hết; trong nhà mát thường vài ngày một lần. Không để chậu sứ đọng nước dưới đáy.</li>
<li><strong>Vị trí:</strong> nơi mát, thoáng, có ánh sáng tán xạ; không để nắng gắt chiếu trực tiếp lên bông, không để gần điều hòa thổi thẳng hay bếp.</li>
<li><strong>Nhiệt độ:</strong> nơi càng mát, hoa càng bền; phòng nóng làm hoa nở nhanh, tàn nhanh.</li>
<li><strong>Không di chuyển nhiều:</strong> như hồ điệp, đổi chỗ liên tục dễ làm nụ rụng.</li>
<li><strong>Xa trái cây chín:</strong> khí ethylene làm nụ vàng, rụng.</li>
<li><strong>Cành cắt cắm bình:</strong> cắt lại gốc, cắm nước sạch, thay nước 2–3 ngày một lần; cành địa lan cắt có thể giữ đẹp vài tuần.</li>
</ul>
<h3>Chăm sau Tết</h3>
<ol>
<li>Khi hoa tàn, cắt cành hoa sát gốc.</li>
<li>Đưa chậu ra nơi thoáng, sáng hơn (ví dụ hiên có lưới che), tưới đều, bón phân cho lan theo liều trên bao bì khi cây ra mầm mới.</li>
<li>Chậu ghép: có thể tách cây trồng lại vào chậu riêng với giá thể thoáng (vỏ thông, than, xơ dừa…).</li>
<li>Địa lan cần mùa mát, đêm lạnh để ra hoa. Ở Đà Lạt cây có thể ra hoa lại mùa sau; ở vùng nóng thường khó.</li>
</ol>'''),
        ('luu-y', 'Lưu ý về hoa địa lan', '''
<table>
<tr><th>Hiện tượng</th><th>Nguyên nhân hay gặp</th><th>Gợi ý</th></tr>
<tr><td>Nụ rụng, vàng nụ</td><td>Đổi chỗ, gió nóng/lạnh, thiếu sáng, gần trái cây chín</td><td>Đặt cố định nơi mát, sáng dịu</td></tr>
<tr><td>Hoa nở hết quá sớm</td><td>Phòng nóng, mua cành đã nở nhiều</td><td>Chuyển chỗ mát; lần sau mua nụ chặt hơn</td></tr>
<tr><td>Lá vàng gốc, thối gốc</td><td>Úng nước, chậu không thoát</td><td>Dốc nước, giảm tưới, kiểm tra lỗ thoát</td></tr>
<tr><td>Cành gãy, đổ</td><td>Que đỡ lỏng, va chạm</td><td>Buộc lại que, đặt nơi ít người qua lại</td></tr>
</table>
<ul>
<li><strong>Hiểu “giá Tết”:</strong> giá địa lan tăng mạnh vài ngày cận Tết. Nếu muốn tiết kiệm, mua sớm hơn với cành còn nhiều nụ và chăm ở nơi mát.</li>
<li><strong>Cẩn thận chậu “ghép vội”:</strong> cây mới ghép, rễ chưa bám, lung lay – đẹp lúc mua nhưng dễ héo nhanh, nhất là khi vận chuyển xa.</li>
<li><strong>Vận chuyển:</strong> chậu địa lan nặng, cành dài; cố định cành vào que, bọc bông bằng túi lưới hoặc giấy mềm, chèn chặt chậu trong thùng.</li>
</ul>
<p>Xem thêm: <a href="/lan-ho-diep-da-lat/">Lan hồ điệp Đà Lạt</a> và <a href="/hoa-tet-da-lat-2027/">Hoa Tết Đà Lạt 2027</a>.</p>'''),
    ],
    faq=[
        ('Địa lan chưng Tết được bao lâu?', 'Địa lan rất bền: chậu chọn đúng độ nở, để nơi mát và tưới vừa phải có thể đẹp khoảng một tháng hoặc hơn; cành cắt cắm bình cũng giữ được vài tuần.'),
        ('Vì sao địa lan hay nở sớm trước Tết?', 'Địa lan phụ thuộc nhiều vào thời tiết. Theo Nhân Dân, trước Tết 2026, thời tiết thất thường và chênh lệch nhiệt độ ngày – đêm lớn khiến nhiều vườn ở Lâm Đồng nở sớm hơn khoảng một tháng.'),
        ('Chậu địa lan nguyên bản và chậu ghép khác gì?', 'Chậu nguyên bản là một bụi cây trồng lâu năm tự ra nhiều cành, giá cao và nuôi tiếp được nhiều năm. Chậu ghép gộp nhiều cây cho đủ cành, giá mềm hơn nhưng cây sau Tết dễ yếu.'),
        ('Bao lâu tưới địa lan một lần?', 'Khi mặt giá thể khô thì tưới đẫm và để nước thoát hết; trong nhà mát thường vài ngày một lần. Không để chậu đọng nước.'),
        ('Giá địa lan Tết khoảng bao nhiêu?', 'Rất khác nhau theo dòng và số cành. Báo Lâm Đồng (2/2026) ghi nhận chậu 3–5 cành có giá vài triệu đến hàng chục triệu đồng; báo Thanh tra ghi chậu ghép 3–7 cành khoảng 3 đến hơn 5 triệu đồng ở thời điểm đó.'),
        ('Sau Tết làm gì với chậu địa lan?', 'Cắt cành hoa tàn sát gốc, đưa chậu ra nơi thoáng sáng hơn, tưới đều, bón phân lan khi cây ra mầm; có thể tách chậu ghép trồng riêng.'),
    ],
    sources=[
        ('Nhân Dân – Nhà vườn lo lắng khi hoa địa lan nở sớm (1/2026)', 'https://nhandan.vn/nha-vuon-lo-lang-khi-hoa-dia-lan-no-som-post938642.html'),
        ('Báo Lâm Đồng – Mang hương sắc xứ ngàn hoa vào hồn Tết Việt (2/2026)', 'https://baolamdong.vn/mang-huong-sac-xu-ngan-hoa-vao-hon-tet-viet-423655.html'),
        ('Thanh tra – Lâm Đồng tất bật chuẩn bị đưa ra thị trường Tết các loài hoa cao cấp (2/2026)', 'https://thanhtra.com.vn/tieu-dung-AA9F50895/lam-dong-tat-bat-chuan-bi-dua-ra-thi-truong-tet-cac-loai-hoa-cao-cap-fd5a1ad20.html'),
        ('Sài Gòn Giải Phóng – Địa lan Tết nở sớm, nhà vườn Đà Lạt kém vui', 'https://www.sggp.org.vn/dia-lan-tet-no-som-nha-vuon-da-lat-kem-vui-post622680.html'),
        ('Lao Động – Nhà vườn Đà Lạt hối hả đưa hoa cao cấp phục vụ thị trường Tết', 'https://news.laodong.vn/kinh-doanh/nha-vuon-da-lat-hoi-ha-dua-hoa-cao-cap-phuc-vu-thi-truong-tet-1653545.ldo'),
    ],
    related=[('Lan hồ điệp Đà Lạt: chọn chậu và chăm', '/lan-ho-diep-da-lat/'),
             ('Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào', '/hoa-tet-da-lat-2027/'),
             ('Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn', '/cach-chon-hoa-tuoi-lau/')],
)

if __name__ == '__main__':
    print(build_article(A))
