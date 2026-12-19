from article import build_article

A = dict(
    slug='hoa-bat-tu-da-lat',
    date='2026-12-19',
    title='Hoa bất tử và hoa khô Đà Lạt: cách chọn, bảo quản giữ màu lâu',
    desc='Hoa bất tử và hoa khô Đà Lạt: bất tử, salem, baby, cẩm tú cầu khô, hoa sấy; cách chọn hàng đẹp, tự làm khô, bảo quản chống ẩm mốc, bạc màu và mang làm quà.',
    h1='Hoa bất tử và hoa khô Đà Lạt: cách chọn, tự làm và bảo quản giữ màu lâu',
    lede='Không phải ai lên Đà Lạt cũng mang được hoa tươi về nhà, nhưng gần như ai cũng có thể mang về một bó <strong>hoa khô</strong>. Từ hoa bất tử, salem, baby đến hồng sấy, cẩm tú cầu khô – hoa khô Đà Lạt giữ được dáng và màu nhiều tháng, thậm chí nhiều năm nếu bảo quản tốt. Bài này giúp bạn phân biệt các loại hoa khô, chọn hàng đẹp, tự làm khô tại nhà và giữ hoa không mốc, không bạc màu.',
    sections=[
        ('cac-loai', 'Các loại hoa khô Đà Lạt phổ biến', '''
<table>
<tr><th>Loại</th><th>Đặc điểm</th><th>Cách khô thường dùng</th></tr>
<tr><td>Hoa bất tử (<em>Helichrysum</em>, cúc bất tử)</td><td>Cánh cứng như giấy, màu vàng, cam, đỏ, hồng, trắng</td><td>Khô tự nhiên rất dễ, giữ màu tốt</td></tr>
<tr><td>Salem (<em>Limonium</em>)</td><td>Chùm nhỏ màu tím, hồng, trắng; đài hoa dạng giấy</td><td>Treo ngược, khô tự nhiên</td></tr>
<tr><td>Baby (<em>Gypsophila</em>)</td><td>Bông li ti trắng như mây</td><td>Treo ngược hoặc khô trong bình</td></tr>
<tr><td>Cẩm tú cầu khô</td><td>Bông tròn lớn, màu cổ điển</td><td>Khô dần trong bình ít nước</td></tr>
<tr><td>Hồng, cúc sấy</td><td>Giữ dáng bông tươi, màu đậm hơn</td><td>Sấy bằng hạt hút ẩm hoặc công nghệ sấy</td></tr>
<tr><td>Cỏ lau, cỏ đuôi thỏ, lá, quả thông</td><td>Phụ liệu tạo dáng</td><td>Phơi khô, có thể nhuộm</td></tr>
<tr><td>Hoa “vĩnh cửu” (preserved)</td><td>Mềm như hoa tươi, giữ được lâu</td><td>Xử lý bằng dung dịch đặc biệt (hàng công nghiệp)</td></tr>
</table>
<p>Lưu ý tên gọi: ở chợ, “hoa bất tử” đôi khi được dùng chung cho mọi loại hoa khô. Thực ra hoa bất tử là một loài riêng thuộc họ Cúc, có cánh tự nhiên khô cứng như giấy ngay cả khi còn trên cây.</p>'''),
        ('da-lat', 'Hoa khô ở Đà Lạt', '''
<p>Đà Lạt có nhiều cửa hàng, xưởng hoa khô phục vụ khách du lịch và bán sỉ. Nổi tiếng nhất là Vườn hoa khô Đà Lạt (Rừng Hoa Đà Lạt) trên đường Mai Anh Đào: theo MIA.vn, nơi này ra mắt tháng 10/2003, rộng khoảng 1.000 m², trưng bày hơn 100 loài hoa khô (cả hoa Đà Lạt lẫn hoa nhập), có tranh hoa khô, giỏ cúc khô, quả cầu thủy tinh hoa hồng… với giá từ vài chục nghìn đến vài triệu đồng. Cũng theo trang này, vé tham quan người lớn khoảng 50.000 đồng.</p>
<p>Các cửa hàng hoa khô thường giới thiệu sản phẩm giữ được nhiều năm. Thực tế, độ bền phụ thuộc rất nhiều vào cách bảo quản tại nhà: nơi ẩm, nhiều nắng, nhiều bụi thì hoa xuống màu nhanh hơn nhiều.</p>
<p>Ngoài cửa hàng, khu bán hoa ở chợ Đà Lạt và các làng hoa cũng bán bó hoa khô, hoa bất tử, salem với giá mềm hơn.</p>'''),
        ('chon-hoa', 'Cách chọn hoa khô đẹp', '''
<ul>
<li><strong>Màu sắc:</strong> đều, không loang, không có mảng bạc màu. Màu quá rực, không tự nhiên có thể là hoa nhuộm – vẫn đẹp nhưng dễ lem khi gặp ẩm.</li>
<li><strong>Độ khô:</strong> khô đều, nhánh giòn vừa; nhánh còn mềm ẩm ở gốc dễ mốc khi về nhà.</li>
<li><strong>Không mốc:</strong> kiểm tra phần gốc nhánh và giữa bó – mốc thường có lớp trắng xám, mùi ẩm.</li>
<li><strong>Không rụng vụn nhiều:</strong> lắc nhẹ bó hoa, rụng quá nhiều là hoa đã quá giòn, để lâu.</li>
<li><strong>Đóng gói:</strong> chọn bó có giấy gói hoặc hộp cứng nếu cần mang đi xa.</li>
</ul>
<h3>Chọn theo mục đích</h3>
<ul>
<li><strong>Quà lưu niệm nhỏ:</strong> bó bất tử hoặc salem mini, lọ thủy tinh hoa khô.</li>
<li><strong>Trang trí nhà:</strong> bình cẩm tú cầu khô, cỏ lau, baby khô.</li>
<li><strong>Quà tặng cao cấp:</strong> hộp hoa hồng sấy hoặc hoa preserved.</li>
</ul>'''),
        ('tu-lam', 'Tự làm hoa khô tại nhà', '''
<h3>1. Treo ngược (dễ nhất)</h3>
<p>Phù hợp: bất tử, salem, baby, cúc nhỏ, oải hương. Chọn hoa đang đẹp nhất, tỉa lá, chia bó nhỏ 5–10 cành, buộc chun và treo ngược nơi khô, tối, thoáng gió khoảng 1–2 tuần.</p>
<h3>2. Khô trong bình</h3>
<p>Phù hợp: cẩm tú cầu, baby. Cắm hoa vào bình chỉ vài cm nước, để nước cạn dần tự nhiên; hoa khô từ từ và giữ dáng xòe.</p>
<h3>3. Sấy bằng hạt hút ẩm</h3>
<p>Phù hợp: hồng, cúc, hoa bông to muốn giữ dáng. Vùi bông hoa trong hộp hạt hút ẩm (silica gel loại dùng cho hoa) vài ngày đến một tuần, đậy kín, rồi lấy ra nhẹ nhàng.</p>
<h3>4. Ép hoa</h3>
<p>Phù hợp: hoa cánh mỏng, lá để làm thiệp, tranh. Kẹp hoa giữa giấy thấm trong sách dày, đè vật nặng 1–3 tuần.</p>
<div class="note">Hoa càng tươi khi bắt đầu làm khô thì hoa khô càng đẹp. Đừng đợi đến khi hoa tàn mới đem đi làm khô.</div>'''),
        ('bao-quan', 'Bảo quản hoa khô giữ màu lâu', '''
<ul>
<li><strong>Tránh ẩm:</strong> đây là “kẻ thù” số một. Không để hoa khô trong nhà tắm, bếp, gần chậu cây tưới nước. Mùa mưa nồm, có thể để kèm gói hút ẩm trong hộp, tủ kính.</li>
<li><strong>Tránh nắng trực tiếp:</strong> ánh nắng làm hoa bạc màu nhanh; đặt nơi có ánh sáng gián tiếp.</li>
<li><strong>Chống bụi:</strong> thổi bụi bằng máy sấy tóc chế độ mát, để xa; hoặc dùng chổi lông mềm. Bình hoa khô đặt trong lồng kính, hộp kính sẽ bền hơn nhiều.</li>
<li><strong>Hạn chế chạm và di chuyển:</strong> hoa khô giòn, dễ gãy vụn.</li>
<li><strong>Xịt keo:</strong> phun nhẹ keo xịt tóc từ khoảng cách xa giúp hoa bớt rụng vụn (tùy chọn, có thể làm hoa hơi bóng).</li>
</ul>
<table>
<tr><th>Vấn đề</th><th>Nguyên nhân</th><th>Cách xử lý</th></tr>
<tr><td>Mốc trắng</td><td>Ẩm, hoa chưa khô hẳn</td><td>Bỏ phần mốc, phơi lại nơi khô thoáng; nặng thì bỏ cả bó</td></tr>
<tr><td>Bạc màu</td><td>Nắng, ánh sáng mạnh</td><td>Chuyển chỗ ít sáng; hoa bạc màu khó phục hồi</td></tr>
<tr><td>Rụng vụn</td><td>Quá khô, va chạm</td><td>Hạn chế di chuyển, xịt keo nhẹ</td></tr>
<tr><td>Lem màu</td><td>Hoa nhuộm gặp ẩm</td><td>Giữ khô, không để gần nước</td></tr>
</table>'''),
        ('luu-y', 'Lưu ý khi mua và dùng hoa khô', '''
<ul>
<li><strong>Hỏi giá trước khi mua:</strong> sản phẩm nghệ thuật từ hoa khô có giá chênh lệch lớn.</li>
<li><strong>Người dị ứng bụi, phấn:</strong> hoa khô có thể tích bụi; nên đặt trong hộp kính hoặc vệ sinh thường xuyên.</li>
<li><strong>Không để gần lửa, nến:</strong> hoa khô rất dễ cháy.</li>
<li><strong>Vật nuôi:</strong> mèo hay nghịch, cắn hoa khô; một số loại (như cẩm tú cầu) có thể gây hại nếu nuốt phải. Để xa tầm với.</li>
<li><strong>Mang đi máy bay, xe khách:</strong> để hoa trong hộp cứng hoặc túi giấy có đệm, không ép, không để dưới vật nặng.</li>
</ul>
<p>Xem thêm từng loại: <a href="/hoa-salem-da-lat/">hoa salem</a>, <a href="/hoa-baby-da-lat/">hoa baby</a>, <a href="/hoa-cam-tu-cau-da-lat/">cẩm tú cầu</a>.</p>'''),
    ],
    faq=[
        ('Hoa bất tử là hoa gì?', 'Hoa bất tử (Helichrysum, cúc bất tử) là loài hoa họ Cúc có cánh tự nhiên khô cứng như giấy, giữ màu rất tốt khi khô; ở chợ, tên này đôi khi được dùng chung cho mọi loại hoa khô.'),
        ('Hoa khô Đà Lạt giữ được bao lâu?', 'Tùy loại và cách bảo quản: để nơi khô, tránh nắng, ít bụi, hoa khô có thể giữ đẹp nhiều tháng đến vài năm; nơi ẩm, nhiều nắng thì xuống màu nhanh hơn nhiều.'),
        ('Làm sao để hoa khô không bị mốc?', 'Chỉ mua hoặc làm hoa đã khô hẳn, để nơi khô thoáng, tránh nhà tắm, bếp; mùa nồm có thể để kèm gói hút ẩm.'),
        ('Tự làm hoa khô tại nhà thế nào?', 'Cách dễ nhất là chia bó nhỏ, treo ngược nơi khô, tối, thoáng gió 1–2 tuần; cẩm tú cầu và baby có thể để khô dần trong bình ít nước.'),
        ('Vườn hoa khô Đà Lạt ở đâu?', 'Vườn hoa khô Đà Lạt (Rừng Hoa Đà Lạt) nằm trên đường Mai Anh Đào, cách trung tâm khoảng 6 km, ra mắt từ tháng 10/2003.'),
        ('Hoa khô có nên đặt trong phòng ngủ?', 'Được, nhưng nên vệ sinh bụi thường xuyên hoặc đặt trong hộp kính, nhất là với người dễ dị ứng bụi.'),
    ],
    sources=[
        ('MIA.vn – Vườn hoa khô Đà Lạt', 'https://mia.vn/cam-nang-du-lich/vuon-hoa-kho-da-lat-lac-minh-trong-nhung-loai-hoa-bat-tu-o-da-lat-1452'),
        ('VinWonders – Khám phá Rừng hoa Đà Lạt', 'https://vinwonders.com/vi/wonderpedia/news/kham-pha-rung-hoa-da-lat/'),
        ('Vietnam Airlines – Vườn hoa Đà Lạt (Rừng Hoa Đà Lạt, showroom hoa khô)', 'https://www.vietnamairlines.com/ca/vi/plan-book/travel/travel-guide/vuon-hoa-da-lat'),
    ],
    related=[('Hoa salem Đà Lạt', '/hoa-salem-da-lat/'),
             ('Hoa baby Đà Lạt', '/hoa-baby-da-lat/'),
             ('Hoa cẩm tú cầu Đà Lạt', '/hoa-cam-tu-cau-da-lat/')],
)
