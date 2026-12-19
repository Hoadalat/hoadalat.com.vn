from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='festival-hoa-da-lat-2026',
    date='2026-12-19',
    title='Festival Hoa Đà Lạt 2026: xem hoa gì, ở đâu, mua hoa thế nào',
    desc='Festival Hoa Đà Lạt 2026 khai mạc 20/12: lịch các không gian hoa, triển lãm lan hồ điệp, chợ Rau – Hoa, các loại hoa nên xem và cách chọn, mang hoa về bền.',
    h1='Festival Hoa Đà Lạt 2026: lịch ngắm hoa, các loại hoa nên xem và cách mua hoa mang về',
    lede='Festival Hoa Đà Lạt lần thứ XI <strong>khai mạc tối Chủ nhật 20/12/2026</strong> tại quảng trường Lâm Viên, với chủ đề “Đà Lạt – Bản giao hòa của sắc hoa và âm nhạc”. Đây là dịp hiếm hoi trong năm để thấy gần như đủ mặt các loại hoa Đà Lạt ở một chỗ: từ cúc, hồng, cát tường ngoài đường phố đến lan hồ điệp trong triển lãm quốc tế. Bài này không bàn chuyện ăn ở, mà tập trung vào <strong>hoa</strong>: xem ở đâu, xem loại gì, nhận ra hoa đẹp ra sao, và <strong>mua hoa mang về thế nào cho bền</strong>.',
    sections=[
        ('tom-tat', 'Tóm tắt nhanh lịch các điểm hoa', '''
<p>Theo Báo Lâm Đồng và Báo Đại Đoàn Kết, Festival năm nay có 12 chương trình chính và 30 chương trình hưởng ứng. Với người yêu hoa, đây là các mốc đáng nhớ:</p>
<table>
<tr><th>Hoạt động</th><th>Thời gian</th><th>Địa điểm</th></tr>
<tr><td>Không gian hoa, đường hoa, tiểu cảnh</td><td>17/12/2026 – 3/1/2027</td><td>Quanh hồ Xuân Hương, các tuyến phố trung tâm</td></tr>
<tr><td>Triển lãm quốc tế hoa lan hồ điệp Lâm Đồng + Triển lãm hoa tươi nghệ thuật quốc tế</td><td>17 – 23/12/2026</td><td>Trường Cao đẳng Đà Lạt</td></tr>
<tr><td>Trưng bày, triển lãm hoa và cây cảnh quốc tế (hơn 300 loài hoa, bonsai)</td><td>Trong mùa Festival (đến 3/1/2027)</td><td>Vườn hoa Đà Lạt</td></tr>
<tr><td>Lễ khai mạc</td><td>Tối 20/12/2026</td><td>Quảng trường Lâm Viên</td></tr>
<tr><td>Hội thảo khoa học – công nghệ chuỗi giá trị hoa</td><td>22/12/2026 (dự kiến)</td><td>Chưa công bố chi tiết</td></tr>
<tr><td>Phiên chợ Rau – Hoa (kèm phố trà, cà phê, rượu vang, sản phẩm OCOP)</td><td>24/12/2026 – 3/1/2027</td><td>Quảng trường Lâm Viên và đường Hồ Tùng Mậu</td></tr>
<tr><td>Bế mạc kết hợp Chào năm mới 2027</td><td>Tối 31/12/2026</td><td>Quảng trường Lâm Viên</td></tr>
</table>
<div class="note">Ngày khai mạc từng được điều chỉnh nhiều lần trong lúc chuẩn bị (có thời điểm dự kiến 12/12). Lịch trên tổng hợp từ báo chí đến ngày 19/12/2026; giờ mở cửa và vé từng điểm nên kiểm tra lại tại chỗ hoặc trên kênh của tỉnh Lâm Đồng.</div>
<p>Điều quan trọng nhất cho người mê hoa: <strong>triển lãm lan hồ điệp chỉ kéo dài đến 23/12</strong>, sớm hơn nhiều so với các không gian hoa ngoài trời. Nếu chỉ có vài ngày ở Đà Lạt, hãy ưu tiên ghé Trường Cao đẳng Đà Lạt trước.</p>'''),
        ('ho-xuan-huong', 'Không gian hoa quanh hồ Xuân Hương: nhận diện từng loại hoa', '''
<p>Phần lớn tiểu cảnh quanh hồ Xuân Hương và các tuyến phố trung tâm được thực hiện cùng Hiệp hội Hoa Đà Lạt, Dalat Hasfarm và các phường. Theo Báo Lâm Đồng (16/12/2026), các tiểu cảnh dùng nhiều loại hoa quen thuộc của Đà Lạt. Đi dạo một vòng hồ, bạn có thể “tập nhận mặt” hoa như sau:</p>
<table>
<tr><th>Loại hoa</th><th>Nhận ra thế nào</th><th>Mua về thì để ý gì</th></tr>
<tr><td>Hoa rum (arum, calla)</td><td>Một “mo” hoa cuộn hình phễu, thân trơn không lá, nhiều màu: trắng, vàng, hồng, tím</td><td>Cuống mềm, dễ gập; cắm ít nước, cắt gốc thường xuyên</td></tr>
<tr><td>Cúc</td><td>Đủ dáng: cúc lưới bông to, cúc chùm nhiều bông nhỏ, cúc mai</td><td>Chọn lá xanh, không vàng; cúc là hoa bền nhất để mang đi xa (<a href="/hoa-cuc-da-lat/">xem bài hoa cúc</a>)</td></tr>
<tr><td>Hồng</td><td>Bông nhiều lớp cánh, dáng cúp, có gai</td><td>Bóp nhẹ đầu bông, chắc tay là hoa mới (<a href="/hoa-hong-da-lat/">xem bài hoa hồng</a>)</td></tr>
<tr><td>Trạng nguyên</td><td>Thực chất là lá bắc đỏ (hoặc hồng, kem) xếp như cánh hoa; bông thật rất nhỏ ở giữa</td><td>Thường bán dạng chậu; tránh gió lạnh, tưới vừa đủ</td></tr>
<tr><td>Sống đời</td><td>Cây mọng nước thấp, chùm hoa nhỏ dày đặc nhiều màu</td><td>Chậu nhỏ, dễ trồng, chịu khô; tránh tưới úng</td></tr>
<tr><td>Cát tường</td><td>Cánh mỏng như lụa, nhiều tầng, màu tím, trắng, hồng, xanh</td><td>Bền trong bình; chọn cành có vài bông nở và nhiều nụ</td></tr>
<tr><td>Hướng dương</td><td>Bông tròn lớn, nhụy nâu, cánh vàng</td><td>Hút nước nhiều, cắm bình sâu; thân to cần bình nặng</td></tr>
<tr><td>Thu hải đường (begonia viking)</td><td>Cây thấp, lá bóng, hoa đỏ/hồng phủ kín bồn</td><td>Hay dùng làm bồn hoa; mua chậu thì để nơi sáng dịu</td></tr>
<tr><td>Lily (huệ tây)</td><td>Bông to hình loa, nhị dài nhiều phấn, thường rất thơm</td><td>Chọn theo độ nụ, tỉa nhị khi nở (<a href="/hoa-lily-da-lat/">xem bài hoa lily</a>)</td></tr>
<tr><td>Lan hồ điệp</td><td>Cành cong, bông dẹt như cánh bướm xếp thành hàng</td><td>Chọn cành nhiều nụ, rễ xanh chắc</td></tr>
<tr><td>Lan vũ nữ</td><td>Chùm hoa nhỏ màu vàng, cánh xòe như váy múa</td><td>Cắt cành khá bền; chậu cần nơi thoáng</td></tr>
<tr><td>Địa lan</td><td>Cành thẳng, nhiều bông dày, lá dài dạng dải</td><td>Hoa Tết sang, rất bền; chậu nặng, khó mang đi xa</td></tr>
</table>
<p>Mẹo nhỏ khi ngắm: tiểu cảnh lúc sáng sớm (khoảng 7–9 giờ) thường tươi nhất, vì hoa vừa được tưới và chưa bị nắng trưa làm rũ. Buổi chiều tối thì ánh đèn đẹp nhưng đông người hơn.</p>'''),
        ('lan-ho-diep', 'Triển lãm quốc tế hoa lan hồ điệp và hoa tươi nghệ thuật (17 – 23/12)', '''
<p>Đây là điểm nhấn “chuyên môn” nhất của Festival năm nay. Theo Báo Lâm Đồng, hai triển lãm khai mạc sáng 17/12/2026 tại <strong>Trường Cao đẳng Đà Lạt</strong> và kéo dài đến <strong>23/12/2026</strong>, trên diện tích khoảng 2.000 m², với chủ đề “Nơi tôn vinh những người góp phần làm nên chuỗi giá trị ngành hoa”.</p>
<ul>
<li><strong>Hơn 20 tiểu cảnh lan hồ điệp</strong> và <strong>14 gian hàng nghệ thuật hoa tươi</strong>.</li>
<li>Hơn 30 doanh nghiệp, nhà vườn, hợp tác xã và đơn vị cung ứng vật tư, công nghệ trưng bày cây giống, hoa cắt cành, hoa chậu cao cấp.</li>
<li>Đơn vị tham gia đến từ Việt Nam, Đài Loan, Hà Lan, Trung Quốc; kèm hội thảo xuất khẩu, diễn đàn giao thương và trao chứng nhận cho đơn vị sản xuất lan hồ điệp chất lượng cao.</li>
<li>Theo báo chí, đây là lần đầu triển lãm lan hồ điệp quốc tế được tổ chức ở Đà Lạt, đặt trong khuôn viên kiến trúc Pháp cổ của Trường Cao đẳng Đà Lạt.</li>
</ul>
<h3>Xem lan hồ điệp sao cho “ra nghề”</h3>
<p>Triển lãm là chỗ lý tưởng để học cách nhìn một chậu lan đẹp trước khi mua lan Tết:</p>
<ul>
<li><strong>Dáng cành:</strong> cành cong đều, bông xếp so le, không có khoảng hở lớn giữa các bông.</li>
<li><strong>Bông:</strong> cánh dày, bóng, không nhăn mép, không đốm nâu hay vết úng nước.</li>
<li><strong>Nụ:</strong> cành còn vài nụ ở đầu ngọn sẽ chưng được lâu hơn cành đã nở hết.</li>
<li><strong>Lá và rễ:</strong> lá xanh dày, cứng; rễ (nếu nhìn thấy qua chậu nhựa trong) xanh bạc, chắc, không thâm đen.</li>
</ul>
<p>Lâm Đồng hiện là tỉnh đi đầu cả nước về lan hồ điệp: theo Hiệp hội Hoa Đà Lạt (đầu tháng 2/2026), toàn tỉnh có khoảng 80 ha trồng hồ điệp, sản lượng khoảng 16 triệu chậu mỗi năm, phần lớn bán trong nước và hơn 1,8 triệu chậu xuất khẩu.</p>
<h3>Triển lãm hoa tươi nghệ thuật</h3>
<p>Song song là triển lãm hoa tươi nghệ thuật quốc tế, với tác phẩm của nghệ nhân trong và ngoài nước (báo chí nhắc đến các florist từ Singapore, Thái Lan, Hồng Kông, Hàn Quốc, Malaysia), trình diễn áo hoa, workshop kỹ thuật cắm hoa và tọa đàm kinh doanh. Nếu bạn làm shop hoa, đây là dịp hiếm để xem tận mắt cách nghệ nhân phối hoa Đà Lạt.</p>'''),
        ('cam-hoa-khong-xop', 'Điều đáng học từ cuộc thi cắm hoa: dùng ống nước thay xốp', '''
<p>Cuộc thi Thiết kế Hoa tươi Nghệ thuật 2026 có vòng chung kết dự kiến gồm 20 tác phẩm, trao 7 danh hiệu, tổng giải thưởng 65 triệu đồng. Một chi tiết rất đáng chú ý trong thể lệ: theo Báo Lâm Đồng, <strong>10/100 điểm dành cho việc dùng ống nước thay cho xốp cắm hoa</strong>, và thí sinh được khuyến khích dùng hoa, lá trồng tại Đà Lạt.</p>
<p>Vì sao điều này quan trọng với người chơi hoa bình thường?</p>
<ul>
<li><strong>Xốp cắm hoa (foam)</strong> tiện nhưng là nhựa khó phân hủy, vụn xốp trôi vào cống rãnh. Ngành hoa thế giới đang dần chuyển sang cách cắm không xốp.</li>
<li><strong>Cắm bằng ống nước nhỏ, bình nước, lưới kẽm hoặc ghim chông (kenzan)</strong> giúp gốc hoa luôn ngập nước sạch, nhiều loại hoa (hồng, cát tường, lily) giữ được lâu hơn.</li>
<li>Khi cắm tại nhà: dùng bình miệng hẹp hoặc đan vài lớp băng keo trong thành ô lưới trên miệng bình rộng để giữ dáng hoa, thay vì mua xốp.</li>
</ul>
<p>Xem thêm các bước giữ hoa cắt cành lâu tàn trong bài <a href="/cach-chon-hoa-tuoi-lau/">Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn</a>.</p>'''),
        ('vuon-hoa', 'Vườn hoa Đà Lạt và các xe hoa', '''
<h3>Triển lãm hoa và cây cảnh quốc tế tại Vườn hoa Đà Lạt</h3>
<p>Theo Báo Lâm Đồng, Công ty Cổ phần Dịch vụ đô thị Đà Lạt tổ chức trưng bày, triển lãm hoa và cây cảnh quốc tế tại Vườn hoa Đà Lạt (vườn hoa thành phố, gần hồ Xuân Hương), dự kiến giới thiệu <strong>hơn 300 loài hoa</strong> cùng các tác phẩm bonsai. Vườn hoa là điểm có thu vé; ngoài mùa lễ hội, một số trang du lịch ghi giá tham khảo năm 2026 khoảng 40.000 đồng/người lớn và 20.000 đồng/trẻ em. Giá trong dịp Festival có thể khác, nên hỏi tại cổng.</p>
<p>Nếu đi cùng trẻ nhỏ hoặc người lớn tuổi, Vườn hoa là lựa chọn dễ chịu: lối đi bằng phẳng hơn phố đi bộ quanh hồ, có nhà kính để tránh gió lạnh.</p>
<h3>Năm xe hoa với hơn 80.000 cành hoa tươi</h3>
<p>Sáng 13/12/2026, lễ diễu hành xe hoa do Dalat Hasfarm thực hiện đã đi quanh khu trung tâm và hồ Xuân Hương. Theo Báo Lâm Đồng, có <strong>5 xe hoa lớn</strong>, mỗi xe thể hiện văn hóa một quốc gia (Việt Nam, Trung Quốc, Nhật Bản, Indonesia, Úc), dùng tổng cộng <strong>hơn 80.000 cành hoa tươi</strong> đặc trưng của Đà Lạt. Sau diễu hành, các xe được đưa về trưng bày trước vườn hoa Bích Câu và sẽ tiếp tục có mặt trong khuôn viên lễ khai mạc ngày 20/12.</p>
<p>Lưu ý: hoa trên xe hoa là hoa cắt cành cắm vào giá đỡ, nên sau vài ngày ngoài trời sẽ có lúc được thay hoặc héo dần. Muốn thấy xe hoa tươi nhất, nên xem sớm.</p>'''),
        ('mua-hoa', 'Mua hoa ở đâu dịp Festival', '''
<h3>Phiên chợ Rau – Hoa (24/12/2026 – 3/1/2027)</h3>
<p>Phiên chợ Rau – Hoa năm nay dự kiến tổ chức tại quảng trường Lâm Viên và đường Hồ Tùng Mậu, kết hợp phố trà, cà phê, rượu vang và sản phẩm OCOP của Lâm Đồng. Ở kỳ Festival 2024, phiên chợ tương tự có khoảng 120 gian hàng rau, hoa, du lịch nông nghiệp và sản phẩm đặc trưng, kèm các buổi dạy cắm hoa. Đây là chỗ tiện để mua hoa cắt cành, hoa chậu nhỏ và hỏi chuyện trực tiếp nhà vườn.</p>
<h3>Chợ Đà Lạt và các làng hoa</h3>
<p>Ngoài phiên chợ, khu bán hoa ở chợ Đà Lạt hoạt động quanh năm, có đủ hồng, cúc, lily, lay ơn, cẩm tú cầu, cẩm chướng. Nếu muốn mua số lượng lớn hoặc xem hoa ngay tại vườn, các làng hoa ven Đà Lạt (Thái Phiên, Vạn Thành, Hà Đông…) là nơi nên ghé; nhiều nhà vườn đang vào vụ hoa Tết nên vườn rất đẹp. Một số hoạt động hưởng ứng Festival cũng có tour thăm làng hoa và khu sản xuất hoa.</p>
<h3>Hỏi gì trước khi mua</h3>
<ul>
<li><strong>Ngày cắt:</strong> hoa cắt hôm nay hay hôm qua? Hoa để lâu trong xô nước ở sạp thường tàn nhanh khi về nhà.</li>
<li><strong>Bao lâu nữa bạn mới về tới nhà:</strong> người bán có kinh nghiệm sẽ chọn giúp độ nụ phù hợp.</li>
<li><strong>Đóng gói đi xa:</strong> hỏi có gói giấy báo ẩm, bọc túi, thùng carton không.</li>
<li><strong>Giá:</strong> giá hoa dịp lễ hội và cận Tết dao động mạnh theo ngày; hỏi giá theo bó hoặc theo cành trước khi lấy.</li>
</ul>'''),
        ('mang-hoa-ve', 'Chọn và mang hoa Đà Lạt về nhà cho bền', '''
<p>Nhiều người mua hoa lúc đang rất hào hứng ở Festival, nhưng tới nhà thì hoa đã rũ. Phần lớn là do chọn sai độ nở và đóng gói chưa đúng. Một số nguyên tắc:</p>
<h3>Loại hoa nào hợp để mang đi xa</h3>
<ul>
<li><strong>Bền, dễ mang:</strong> cúc (đặc biệt cúc chùm, cúc lưới), cát tường, cẩm chướng, hoa baby, lay ơn còn nụ, lily còn nụ.</li>
<li><strong>Cần cẩn thận:</strong> hồng (dễ gục cổ nếu thiếu nước), cẩm tú cầu (mất nước rất nhanh qua bông), hướng dương (thân to, nặng).</li>
<li><strong>Khó mang xa:</strong> địa lan chậu, hoa chậu lớn, tiểu cảnh – nặng và dễ gãy; nên hỏi người bán về dịch vụ gửi xe.</li>
</ul>
<h3>Đóng gói</h3>
<ol>
<li>Chọn hoa ở độ <strong>nụ hé</strong> thay vì đã nở bung nếu hành trình dài hơn nửa ngày.</li>
<li>Quấn gốc bằng giấy hoặc bông thấm nước, bọc túi nilon và buộc kín để giữ ẩm.</li>
<li>Bọc phần bông bằng giấy báo hoặc giấy kraft thành hình phễu để hoa không va chạm.</li>
<li>Để hoa nằm ngang ở chỗ mát trên xe, tránh gần cửa gió nóng hay cốp xe bị nắng chiếu.</li>
<li>Nếu đi máy bay, hỏi trước hãng bay về quy định mang hoa tươi trong hành lý.</li>
</ol>
<h3>Về tới nhà</h3>
<ol>
<li>Mở giấy gói, tỉa lá ở phần sẽ ngâm nước.</li>
<li>Cắt xiên gốc 2–3 cm bằng dao sắc rồi cắm ngay vào nước sạch.</li>
<li>Để hoa “uống nước” vài giờ ở chỗ mát trước khi bày ra nơi nóng hơn.</li>
<li>Với cẩm tú cầu bị rũ: ngâm cả bông vào nước mát khoảng 30 phút, nhiều trường hợp sẽ tươi lại.</li>
</ol>
<div class="note">Đà Lạt cuối tháng 12 lạnh và khô, trong khi phần lớn nơi khách đến (TP.HCM, miền Tây, miền Trung) nóng hơn nhiều. Hoa sẽ nở nhanh hơn khi về chỗ ấm, nên mua nụ chặt hơn một chút so với khi chưng tại Đà Lạt.</div>'''),
        ('luu-y', 'Lưu ý khi ngắm hoa ở Festival', '''
<ul>
<li><strong>Không hái, không bẻ hoa ở tiểu cảnh</strong>, không giẫm lên bồn hoa để chụp ảnh. Nhiều tiểu cảnh dùng hoa chậu đặt sát nhau, giẫm một chỗ có thể làm đổ cả mảng.</li>
<li><strong>Đừng cho trẻ nhỏ hay thú cưng ăn, liếm hoa:</strong> một số hoa trưng bày như trạng nguyên (nhựa trắng gây kích ứng), lily (rất độc với mèo) cần để xa tầm tay.</li>
<li><strong>Người dị ứng phấn hoa</strong> nên mang khẩu trang, nhất là khi vào nhà kính hoặc khu trưng bày kín.</li>
<li><strong>Trời lạnh và nắng hanh:</strong> sáng tối lạnh, trưa nắng; mang áo ấm, kem chống nắng và nước uống vì sẽ đi bộ nhiều.</li>
<li><strong>Đông người cao điểm:</strong> tối khai mạc 20/12, các ngày cuối tuần và đêm 31/12 rất đông; khu trung tâm có thể hạn chế xe. Muốn ngắm hoa thong thả, đi sáng sớm ngày thường.</li>
</ul>
<p>Nếu cần thông tin đi lại, lưu trú và lịch trình du lịch trong mùa Festival, bạn có thể xem cẩm nang của trang du lịch <a href="https://ladotravel.com/blog/festival-hoa-da-lat-2026/" rel="noopener" target="_blank">LaDo Travel – Festival Hoa Đà Lạt 2026</a>.</p>'''),
        ('nganh-hoa', 'Vì sao Festival là dịp đặc biệt của ngành hoa Đà Lạt', '''
<p>Festival Hoa Đà Lạt thường tổ chức hai năm một lần (kỳ thứ X vào năm 2024). Năm 2026, Lâm Đồng mở rộng Festival ra phạm vi toàn tỉnh, có hoạt động ở cả Phan Thiết và Gia Nghĩa, hướng tới mô hình “Festival hoa quanh năm”.</p>
<p>Đằng sau những tiểu cảnh là một ngành sản xuất lớn: theo Báo Lâm Đồng (12/2026), toàn tỉnh có khoảng 12.610 ha trồng hoa, sản lượng ước khoảng 5,18 tỷ cành; Chủ tịch Hiệp hội Hoa Đà Lạt cho biết Lâm Đồng có hơn 400 loài hoa với hàng nghìn giống. Festival cũng là nơi doanh nghiệp giới thiệu giống hoa mới đã đăng ký bảo hộ, công nghệ sản xuất và tìm đối tác xuất khẩu.</p>
<p>Với người mua hoa, điều đó có nghĩa là cuối tháng 12 là lúc nhà vườn bước vào vụ hoa Tết – thời điểm đẹp để vừa xem Festival, vừa tìm hiểu trước hoa Tết. Xem thêm: <a href="/hoa-tet-da-lat-2027/">Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào, chưng sao cho lâu</a>.</p>'''),
    ],
    faq=[
        ('Festival Hoa Đà Lạt 2026 khai mạc ngày nào, ở đâu?', 'Lễ khai mạc Festival Hoa Đà Lạt lần thứ XI diễn ra tối Chủ nhật 20/12/2026 tại quảng trường Lâm Viên, phường Xuân Hương – Đà Lạt. Bế mạc kết hợp chào năm mới 2027 vào tối 31/12/2026, cũng tại quảng trường Lâm Viên.'),
        ('Các không gian hoa mở đến khi nào?', 'Theo báo chí địa phương, các không gian hoa quanh hồ Xuân Hương, các tuyến phố trung tâm, Vườn hoa Đà Lạt và Trường Cao đẳng Đà Lạt mở từ 17/12/2026 đến hết 3/1/2027. Riêng triển lãm lan hồ điệp và hoa tươi nghệ thuật chỉ đến 23/12/2026.'),
        ('Xem triển lãm lan hồ điệp ở đâu?', 'Triển lãm quốc tế hoa lan hồ điệp Lâm Đồng và Triển lãm hoa tươi nghệ thuật quốc tế đặt tại Trường Cao đẳng Đà Lạt, từ 17 đến 23/12/2026, rộng khoảng 2.000 m², có hơn 20 tiểu cảnh lan hồ điệp và 14 gian hàng hoa tươi nghệ thuật.'),
        ('Ngắm hoa ở Festival có mất phí không?', 'Không gian hoa ngoài trời quanh hồ Xuân Hương và các tuyến phố xem tự do. Một số điểm như Vườn hoa Đà Lạt có thu vé; giá trong mùa Festival nên hỏi tại cổng.'),
        ('Mua hoa ở đâu trong dịp Festival Hoa Đà Lạt?', 'Phiên chợ Rau – Hoa dự kiến diễn ra từ 24/12/2026 đến 3/1/2027 tại quảng trường Lâm Viên và đường Hồ Tùng Mậu. Ngoài ra có khu bán hoa ở chợ Đà Lạt và các làng hoa như Thái Phiên, Vạn Thành.'),
        ('Hoa nào mua ở Đà Lạt mang về xa vẫn bền?', 'Cúc, cát tường, cẩm chướng, hoa baby, lay ơn và lily còn nụ là những loại bền khi mang đi xa. Nên chọn hoa ở độ nụ hé, quấn gốc bằng giấy ẩm, bọc kín và để nơi mát trên đường đi.'),
    ],
    sources=[
        ('Báo Lâm Đồng – Thống nhất khai mạc Festival Hoa Đà Lạt lần thứ XI ngày 20/12/2026', 'https://baolamdong.vn/lam-dong-thong-nhat-khai-mac-festival-hoa-da-lat-lan-thu-xi-ngay-20-12-2026-475414.html'),
        ('Báo Lâm Đồng – Festival Hoa Đà Lạt lần thứ XI: 42 chương trình, hoạt động chờ đón du khách (28/11/2026)', 'https://baolamdong.vn/festival-hoa-da-lat-lan-thu-xi-42-chuong-trinh-hoat-dong-cho-don-du-khach-476046.html'),
        ('Báo Lâm Đồng – Festival Hoa: không gian sáng tạo và kết nối (12/12/2026)', 'https://baolamdong.vn/festival-hoa-khong-gian-sang-tao-va-ket-noi-478366.html'),
        ('Báo Lâm Đồng – 80.000 cành hoa tươi khoe sắc trong lễ diễu hành xe hoa (13/12/2026)', 'https://baolamdong.vn/80-000-canh-hoa-tuoi-khoe-sac-trong-le-dieu-hanh-xe-hoa-tai-da-lat-478553.html'),
        ('Báo Lâm Đồng – Khai mạc triển lãm hoa lan hồ điệp quốc tế (17/12/2026)', 'https://baolamdong.vn/lam-dong-khai-mac-trien-lam-hoa-lan-ho-diep-quoc-te-479130.html'),
        ('Báo Lâm Đồng – Festival Hoa: nơi hội tụ những giống hoa mới và công nghệ hiện đại (16/12/2026)', 'https://baolamdong.vn/festival-hoa-noi-hoi-tu-nhung-giong-hoa-moi-o-lam-dong-va-cong-nghe-hien-dai-478920.html'),
        ('Báo Lâm Đồng – Festival Hoa Đà Lạt: nơi tôn vinh những người tạo ra chuỗi giá trị ngành hoa', 'https://baolamdong.vn/festival-hoa-da-lat-noi-ton-vinh-nhung-nguoi-tao-ra-chuoi-gia-tri-nganh-hoa-474270.html'),
        ('Báo Mới – Hoa trên nền di sản (triển lãm lan hồ điệp tại Trường Cao đẳng Đà Lạt)', 'https://baomoi.com/hoa-tren-nen-di-san-c56784991.epi'),
        ('Báo Đại Đoàn Kết – Festival Hoa Đà Lạt lần thứ XI khai mạc vào tối 20/12', 'https://daidoanket.vn/lam-dong-festival-hoa-da-lat-lan-thu-xi-nam-2026-khai-mac-vao-toi-20-12.html'),
        ('Báo Nông nghiệp và Môi trường – Lan hồ điệp Lâm Đồng khoe sắc đón xuân', 'https://nongnghiepmoitruong.vn/video/lan-ho-diep-lam-dong-khoe-sac-don-xuan-tv797524.html'),
        ('Báo Văn hóa – Phiên chợ Rau, Hoa Đà Lạt năm 2024', 'https://baovanhoa.vn/du-lich/da-lat-hut-du-khach-bang-san-pham-rau-hoa-114265.html'),
        ('Tuổi Trẻ – Festival hoa Đà Lạt diễn ra cả ở Phan Thiết, Gia Nghĩa', 'https://tuoitre.vn/festival-hoa-da-lat-dien-ra-ca-o-phan-thiet-gia-nghia-20260506122926422.htm'),
        ('VinWonders – Vườn hoa thành phố Đà Lạt (giá vé tham khảo)', 'https://vinwonders.com/vi/bai-viet-du-lich/vuon-hoa-thanh-pho-da-lat/'),
    ],
    related=[('Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào', '/hoa-tet-da-lat-2027/'),
             ('Cách chọn hoa tươi và chăm hoa cắt cành lâu tàn', '/cach-chon-hoa-tuoi-lau/'),
             ('Hoa lily Đà Lạt: cách chọn, chăm sóc và lưu ý', '/hoa-lily-da-lat/'),
             ('Hoa cúc Đà Lạt: các loại cúc, cách chọn và chăm', '/hoa-cuc-da-lat/')],
)

if __name__ == '__main__':
    print(build_article(A))
    print(refresh_sitemap(), 'url trong sitemap')
    print('link hỏng:', check_links())
