from article import build_article

A = dict(
    slug='hoa-tulip-da-lat',
    date='2026-12-19',
    title='Hoa tulip Đà Lạt: cách chọn, cắm bình và chăm tulip chậu Tết',
    desc='Hoa tulip (uất kim hương) Đà Lạt: tulip cắt cành và tulip chậu, các màu và ý nghĩa; cách chọn nụ, cắm bình nước lạnh, xử lý cong cuống và chăm chậu chưng Tết.',
    h1='Hoa tulip Đà Lạt: cách chọn, cắm bình và chăm tulip chậu chưng Tết',
    lede='Tulip (uất kim hương) là loài hoa xứ lạnh gắn với Hà Lan, nhưng từ lâu đã được trồng ở Đà Lạt nhờ khí hậu mát quanh năm. Tulip có dáng chén úp, sáu cánh dày ôm gọn, nhiều màu rực rỡ – rất được chuộng làm quà Tết, quà 14/2 và chưng phòng khách. Tulip có vài “tính cách” riêng: <strong>cuống vẫn dài ra sau khi cắt</strong> và <strong>uốn cong theo ánh sáng</strong>. Bài này hướng dẫn chọn và chăm tulip cho đúng.',
    sections=[
        ('dac-diem', 'Tulip ở Đà Lạt: đặc điểm và mùa', '''
<p>Tulip (<em>Tulipa</em>) mọc từ củ, có nguồn gốc vùng núi Trung Á, Thổ Nhĩ Kỳ trước khi trở thành biểu tượng của Hà Lan. Ở Việt Nam, tulip được trồng chủ yếu tại Đà Lạt từ củ giống nhập khẩu. VnExpress từng ghi nhận cảnh người trồng hoa Đà Lạt thu hoạch những cây tulip – giống hoa xứ lạnh Hà Lan đã được thuần và phát triển tại Đà Lạt – song song với ly, hồng cho mùa Tết. Báo Đầu tư cũng cho biết nhiều giống tulip cho các lễ hội hoa lớn được nhập trực tiếp từ Hà Lan và ươm trồng tại Đà Lạt vì điều kiện thời tiết lý tưởng.</p>
<p>Tulip ở Đà Lạt xuất hiện nhiều nhất vào <strong>mùa Tết và các lễ hội hoa</strong>. Theo Tuổi Trẻ, tại Festival Hoa Đà Lạt 2012, Hiệp hội Hoa Đà Lạt từng trưng bày thảm hoa tulip với 120.000 đơn vị hoa. Vì phụ thuộc củ nhập, số lượng tulip ít và giá cao hơn nhiều loại hoa phổ biến khác.</p>
<p>Một củ tulip thường chỉ cho một bông. Sau khi ra hoa, củ ở vùng khí hậu nhiệt đới hầu như không ra hoa lại – vì vậy tulip chậu thường được xem là hoa chưng một mùa.</p>'''),
        ('mau-sac', 'Màu tulip và ý nghĩa', '''
<table>
<tr><th>Màu</th><th>Ý nghĩa thường gặp</th><th>Hợp dịp</th></tr>
<tr><td>Đỏ</td><td>Tình yêu nồng nàn</td><td>14/2, kỷ niệm</td></tr>
<tr><td>Hồng</td><td>Yêu thương, quan tâm</td><td>Tặng mẹ, bạn bè</td></tr>
<tr><td>Vàng</td><td>Vui vẻ, ấm áp, may mắn</td><td>Tết, chúc mừng</td></tr>
<tr><td>Trắng</td><td>Thuần khiết, khởi đầu mới</td><td>Cưới, tân gia</td></tr>
<tr><td>Tím</td><td>Sang trọng, quý phái</td><td>Quà tặng cao cấp</td></tr>
<tr><td>Cánh kép, viền, sọc</td><td>Độc đáo</td><td>Chơi hoa lạ</td></tr>
</table>
<p>Nhìn chung, tulip tượng trưng cho tình yêu trọn vẹn, sự sang trọng và khởi đầu mới – rất hợp với không khí đầu năm.</p>'''),
        ('chon-hoa', 'Cách chọn tulip', '''
<h3>Tulip cắt cành</h3>
<ul>
<li><strong>Chọn nụ đã lên màu</strong> nhưng còn khép (dáng giọt nước, cánh chưa mở). Tulip nở rất nhanh trong phòng ấm; mua bông đã mở rộng sẽ tàn sớm.</li>
<li><strong>Cuống:</strong> thẳng, chắc, xanh; không mềm oặt, không gãy gần bông.</li>
<li><strong>Lá:</strong> xanh, căng, không vàng mép.</li>
<li><strong>Cánh:</strong> không dập, không vết thâm ở mép.</li>
</ul>
<h3>Tulip chậu</h3>
<ul>
<li>Chọn chậu có nhiều nụ còn khép, đều chiều cao.</li>
<li>Lá xanh, đứng thẳng; gốc chắc.</li>
<li>Giá thể ẩm vừa, không sũng nước, không mùi.</li>
</ul>
<h3>Mua sỉ</h3>
<ul>
<li>Hỏi màu, chiều dài cuống, độ nụ, số cành mỗi bó, ngày cắt.</li>
<li>Tulip cực kỳ nhạy với nhiệt độ: hàng đi xa phải giữ lạnh, xếp đứng, nụ thật chặt.</li>
</ul>'''),
        ('cham-soc', 'Cách cắm tulip cắt cành', '''
<ol>
<li><strong>Cắt gốc 1–2 cm</strong> bằng dao sắc.</li>
<li><strong>Cắm bình nước lạnh, sạch</strong>, mực nước vừa phải (khoảng 1/3 cuống). Tulip thích nước mát.</li>
<li><strong>Bình cao hơn một nửa cuống</strong> để đỡ thân – tulip có thể <strong>dài thêm vài cm sau khi cắt</strong> và cong dần ra ngoài bình.</li>
<li><strong>Đặt nơi mát, tránh nắng và nguồn nhiệt</strong>; phòng càng ấm, hoa càng nở nhanh, tàn nhanh.</li>
<li><strong>Thay nước, cắt gốc 2 ngày một lần.</strong></li>
<li><strong>Không cắm chung bình với thủy tiên</strong> mới cắt: nhựa thủy tiên làm các hoa khác nhanh héo (nếu muốn cắm chung, ngâm riêng thủy tiên vài giờ trước).</li>
</ol>
<h3>Tulip bị cong cuống</h3>
<p>Tulip uốn về phía ánh sáng và dài ra sau khi cắt, nên cong là tự nhiên. Muốn cành thẳng:</p>
<ul>
<li>Cuộn cả bó trong giấy báo thành ống thẳng, dựng trong nước lạnh vài giờ, rồi mới cắm.</li>
<li>Xoay bình mỗi ngày nếu ánh sáng chiếu từ một phía.</li>
<li>Hoặc tận dụng dáng cong mềm để cắm bình kiểu tự nhiên – rất đẹp.</li>
</ul>
<h3>Chăm tulip chậu</h3>
<ul>
<li>Đặt nơi mát, sáng dịu; tránh nắng gắt và phòng nóng.</li>
<li>Giữ giá thể hơi ẩm; tưới ít, không để đọng nước (củ dễ thối).</li>
<li>Ở vùng nóng, tulip chậu nở và tàn nhanh hơn ở Đà Lạt; mua nụ chặt và mua sát ngày cần chưng.</li>
</ul>'''),
        ('luu-y', 'Lưu ý về hoa tulip', '''
<table>
<tr><th>Hiện tượng</th><th>Nguyên nhân hay gặp</th><th>Gợi ý</th></tr>
<tr><td>Hoa nở bung và tàn trong 2–3 ngày</td><td>Phòng nóng, mua bông đã mở</td><td>Mua nụ khép, để nơi mát</td></tr>
<tr><td>Cuống cong, gục</td><td>Hướng sáng, dài ra sau cắt, thiếu nước</td><td>Cuộn giấy báo dựng thẳng, thêm nước</td></tr>
<tr><td>Củ chậu thối</td><td>Tưới quá nhiều</td><td>Tưới ít, thoát nước tốt</td></tr>
</table>
<ul>
<li><strong>Vật nuôi:</strong> theo ASPCA (Mỹ), tulip có thể gây độc cho chó, mèo, đặc biệt phần củ; để chậu, bình xa tầm vật nuôi.</li>
<li><strong>Da nhạy cảm:</strong> người làm hoa tiếp xúc nhiều với tulip có thể bị kích ứng da; nên đeo găng khi xử lý số lượng lớn.</li>
<li><strong>Không trông đợi ra hoa lại:</strong> ở vùng nóng, củ tulip sau Tết gần như không ra hoa lại.</li>
</ul>
<p>Xem thêm: <a href="/hoa-chau-da-lat/">Hoa chậu Đà Lạt</a> và <a href="/hoa-tet-da-lat-2027/">Hoa Tết Đà Lạt 2027</a>.</p>'''),
    ],
    faq=[
        ('Tulip có trồng được ở Đà Lạt không?', 'Có. Tulip được trồng tại Đà Lạt từ củ giống nhập khẩu, xuất hiện nhiều nhất vào mùa Tết và các lễ hội hoa.'),
        ('Tulip cắm bình được bao lâu?', 'Thường khoảng 5–7 ngày nếu mua nụ còn khép, cắm nước lạnh và để nơi mát; phòng nóng thì hoa tàn nhanh hơn.'),
        ('Vì sao tulip bị cong cuống?', 'Tulip uốn về phía ánh sáng và cuống còn dài thêm sau khi cắt. Cuộn bó hoa trong giấy báo dựng thẳng trong nước lạnh vài giờ và xoay bình mỗi ngày sẽ giúp cành thẳng hơn.'),
        ('Có nên cắm tulip chung với thủy tiên?', 'Không nên cắm chung ngay, vì nhựa thủy tiên mới cắt làm hoa khác mau héo; nếu muốn, ngâm riêng thủy tiên vài giờ trước.'),
        ('Tulip chậu sau Tết có ra hoa lại không?', 'Ở vùng khí hậu nóng, củ tulip gần như không ra hoa lại; tulip chậu thường được xem là hoa chưng một mùa.'),
        ('Tulip có độc với chó mèo không?', 'Theo ASPCA, tulip có thể gây độc cho chó mèo, nhất là phần củ; nên để xa tầm vật nuôi.'),
    ],
    sources=[
        ('VnExpress – Mùa xuân đến Đà Lạt săn hoa', 'https://vnexpress.net/mua-xuan-den-da-lat-san-hoa-2943515.html'),
        ('Báo Đầu tư – Ngắm hoa tulip (giống nhập từ Hà Lan, ươm trồng tại Đà Lạt)', 'https://baodautu.vn/ngam-hoa-tulip-tai-ba-na-hills-d95452.html'),
        ('Tuổi Trẻ – Hoa tulip khoe sắc ở phố núi', 'https://tuoitre.vn/hoa-tulip-khoe-sac-o-pho-nui-471561.htm'),
        ('Pháp luật Việt Nam – Mê hoặc uất kim hương', 'https://baophapluat.vn/me-hoac-uat-kim-huong-post154455.html'),
        ('ASPCA – Toxic and Non-Toxic Plants (Tulip)', 'https://www.aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants'),
    ],
    related=[('Hoa chậu Đà Lạt', '/hoa-chau-da-lat/'),
             ('Hoa Tết Đà Lạt 2027', '/hoa-tet-da-lat-2027/'),
             ('Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn', '/cach-chon-hoa-tuoi-lau/')],
)
