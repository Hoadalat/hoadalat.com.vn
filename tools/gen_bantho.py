from article import build_article
A = dict(
    slug='hoa-ban-tho-ngay-tet',
    date='2026-12-20',
    title='Hoa bàn thờ ngày Tết: chọn loài, màu và cắm bình bền qua mùng',
    desc='Hoa bàn thờ ngày Tết: nên chọn cúc, lay ơn, hồng hay lily, hoa thường kiêng, màu và số bông, chọn độ nụ, cách cắm bình thờ và giữ hoa tươi qua mùng.',
    h1='Hoa bàn thờ ngày Tết: chọn loài hoa, màu sắc và cách cắm bình thờ bền qua mùng',
    lede='Bình hoa trên bàn thờ là thứ được nhìn nhiều nhất trong mấy ngày Tết, nhưng cũng là bình khó chăm nhất: gần nhang khói, đèn nóng, sát mâm ngũ quả và phải đẹp liền từ tất niên đến hết mùng. Bài này giúp anh chị <strong>chọn đúng loài hoa, đúng màu, đúng độ nụ</strong>, cắm bình thờ cân đối và giữ hoa tươi qua Tết Đinh Mùi 2027 (mùng 1 là thứ Bảy, 6/2/2027) bằng những loại hoa Đà Lạt dễ mua ở mọi chợ.',
    sections=[
        ('khac-biet', 'Hoa bàn thờ khác hoa trang trí ở chỗ nào?', '''
<p>Cùng là hoa Tết, nhưng hoa đặt lên bàn thờ gia tiên có những yêu cầu riêng mà bình hoa phòng khách không cần. Hiểu rõ mấy yêu cầu này thì chọn hoa sẽ đỡ phân vân hơn nhiều:</p>
<ul>
<li><strong>Phải bền:</strong> bình thờ thường được cắm từ 27–29 tháng Chạp và giữ ít nhất tới mùng 3–4. Nhiều nhà còn muốn hoa đẹp đến ngày hóa vàng hoặc rằm tháng Giêng. Vì vậy hoa bền trong bình được ưu tiên hơn hoa đẹp nhưng mau tàn.</li>
<li><strong>Ít rơi rớt:</strong> phấn hoa, cánh rụng rơi xuống bát hương, mâm cỗ là điều nhiều gia đình không muốn. Hoa nhiều phấn phải tỉa nhị, hoa dễ rụng cánh nên tránh.</li>
<li><strong>Dáng đứng, trang nghiêm:</strong> bàn thờ cần sự cân đối. Hoa cành thẳng (lay ơn), bông tròn đều (cúc đại đóa) dễ tạo dáng trang trọng hơn hoa rủ, hoa dáng phóng khoáng.</li>
<li><strong>Hương dịu:</strong> bàn thờ đã có mùi nhang trầm; hoa mùi quá nồng dễ làm không gian ngột ngạt.</li>
<li><strong>Hợp phong tục:</strong> có những loài hoa được nhiều nơi kiêng bày lên bàn thờ vì tên gọi hoặc quan niệm dân gian (xem mục bên dưới). Đây không phải quy định chung, nhưng nên biết để không làm người lớn trong nhà phật ý.</li>
<li><strong>Chịu được nơi khó:</strong> bàn thờ thường kê cao, gần đèn điện, đèn dầu, nhang khói – những thứ làm không khí quanh hoa nóng và khô hơn, khiến hoa hút nước nhanh và mau tàn hơn bình đặt dưới thấp.</li>
</ul>
<p>Mốc thời gian Tết Đinh Mùi cần nhớ: 23 tháng Chạp (cúng ông Công ông Táo) rơi vào 30/1/2027; năm nay tháng Chạp không có ngày 30, nên <strong>29 tháng Chạp (5/2/2027) là ngày tất niên</strong>; mùng 1 là 6/2/2027; rằm tháng Giêng là 20/2/2027.</p>'''),
        ('loai-hoa', 'Các loại hoa Đà Lạt hợp cắm bàn thờ ngày Tết', '''
<p>Phần lớn hoa thờ bán khắp cả nước dịp Tết là hoa trồng ở Đà Lạt – Lâm Đồng: cúc, lay ơn, hồng, lily, cát tường, đồng tiền, cẩm chướng, địa lan. Bảng dưới so sánh nhanh từng loại theo tiêu chí bàn thờ:</p>
<table>
<tr><th>Loại hoa</th><th>Vì sao hợp bàn thờ</th><th>Cần lưu ý</th><th>Độ bền trong bình</th></tr>
<tr><td><a href="/hoa-cuc-da-lat/">Cúc</a> (cúc đại đóa vàng, cúc lưới, cúc chùm)</td><td>Màu vàng, trắng trang nghiêm; ý cầu sống lâu, sung túc; ít phấn, ít mùi</td><td>Lá cúc thường vàng trước hoa – tỉa bớt lá; cổ bông to dễ gục nếu thiếu nước</td><td>Cao – thuộc nhóm bền nhất</td></tr>
<tr><td><a href="/hoa-lay-on-da-lat/">Lay ơn</a></td><td>Cành thẳng, cao, nhiều nụ nở dần từ dưới lên; dáng trang trọng, hợp bình cao</td><td>Nặng đầu, cần bình nặng; cắm nghiêng đầu bông sẽ tự cong lên</td><td>Khoảng một tuần (cắm 27 Tết thường tàn khoảng mùng 4)</td></tr>
<tr><td><a href="/hoa-hong-da-lat/">Hồng</a> đỏ</td><td>Màu đỏ tươi tượng trưng may mắn, hợp đặt cạnh cúc vàng</td><td>Có gai – nên tuốt gai; một số nhà kiêng hoa có gai trên bàn thờ</td><td>Trung bình; hồng đã héo rất khó hồi lại</td></tr>
<tr><td><a href="/hoa-lily-da-lat/">Lily (ly)</a></td><td>Bông to, sang, thơm</td><td>Phấn nhiều – tỉa nhị ngay khi nở; một số người kiêng chữ “ly” (chia ly); độc với mèo</td><td>Khá, nếu tỉa nhị và tránh trái cây chín</td></tr>
<tr><td><a href="/dia-lan-da-lat/">Địa lan</a> cắt cành</td><td>Rất bền, màu vàng, đỏ, xanh lục trang nhã</td><td>Có nhà kiêng hoa “lan” trên bàn thờ – hỏi người lớn trước; giá thường cao hơn hoa khác</td><td>Rất cao – có thể nhiều tuần</td></tr>
<tr><td><a href="/hoa-cat-tuong-da-lat/">Cát tường</a></td><td>Tên gọi mang ý hanh thông; màu trắng, kem, hồng nhạt nhẹ nhàng</td><td>Màu tím nên cắm xen màu sáng; cành mảnh, làm hoa phụ</td><td>Khá</td></tr>
<tr><td><a href="/hoa-dong-tien-da-lat/">Đồng tiền</a></td><td>Tên gợi tài lộc; màu đỏ, cam, vàng rực</td><td>Cuống mềm dễ gục đầu – cắm nước nông, nước sạch, thay thường xuyên</td><td>Trung bình</td></tr>
<tr><td><a href="/hoa-cam-chuong-da-lat/">Cẩm chướng</a></td><td>Bông nhỏ, nhiều màu, làm đầy bình thờ tròn</td><td>Rất nhạy khí ethylene từ trái cây chín – để xa mâm quả</td><td>Khá đến cao nếu xa trái cây</td></tr>
</table>
<p>Ngoài các loại trên, nhiều gia đình còn dùng huệ trắng, sen, vạn thọ, đào, mai trên bàn thờ – tùy vùng miền và tùy mùa. Riêng vạn thọ có hai cách nhìn trái ngược: có nơi xem là hoa cầu sống lâu, có nơi lại kiêng vì gắn với hình ảnh nghĩa trang và mùi hơi hắc.</p>
<p><strong>Gợi ý kết hợp an toàn cho người mới:</strong> lay ơn (hoa chính, tạo dáng cao) + cúc vàng (hoa phụ, làm đầy miệng bình) + vài cành lá. Bộ ba này bền, ít phấn, ít bị kiêng, dễ mua và hợp gần như mọi kiểu bàn thờ.</p>'''),
        ('hoa-kieng', 'Những loài hoa thường được kiêng bày bàn thờ', '''
<p>Các kiêng kỵ dưới đây là <strong>quan niệm dân gian</strong>, được báo chí tổng hợp lại, không phải quy định bắt buộc và mỗi vùng, mỗi nhà một khác. Cách tốt nhất vẫn là hỏi ông bà, cha mẹ trong nhà trước khi mua.</p>
<table>
<tr><th>Loài hoa</th><th>Lý do thường được nêu</th><th>Nếu vẫn muốn dùng</th></tr>
<tr><td>Phong lan</td><td>Chữ “phong” bị liên tưởng tới phóng túng; hoa mong manh</td><td>Để ở phòng khách thay vì bàn thờ</td></tr>
<tr><td>Nhài, dạ hương (hoa nở về đêm)</td><td>Bị xem là không thanh khiết cho bàn thờ gia tiên</td><td>Dùng trang trí ngoài hiên, phòng khách</td></tr>
<tr><td>Hoa ly</td><td>Chữ “ly” gợi chia ly, ly tán (với một số người)</td><td>Nhiều nhà vẫn chưng ly bình thường; nếu dùng thì tỉa nhị</td></tr>
<tr><td>Vạn thọ</td><td>Một số nơi gắn với nghĩa trang; mùi hắc</td><td>Nơi khác lại xem là hoa cầu sống lâu – theo thói quen gia đình</td></tr>
<tr><td>Móng rồng, hoa có gai nhọn</td><td>Cánh nhọn, gai góc tạo cảm giác không hòa thuận</td><td>Với hồng: tuốt sạch gai trước khi cắm</td></tr>
<tr><td>Hoa khô, hoa giả</td><td>Bị cho là thiếu sinh khí trong dịp đầu năm</td><td>Hoa khô hợp trang trí lâu dài hơn là thờ cúng ngày Tết</td></tr>
</table>
<p>Lưu ý: trong khi một số bài viết khuyên tránh ly và vạn thọ, các bài khác lại xếp chính hai loài này vào nhóm hoa Tết tốt lành. Điều đó cho thấy không có “danh sách chuẩn” – thói quen của gia đình mình mới là thước đo.</p>'''),
        ('mau-so-bong', 'Chọn màu hoa và số bông', '''
<h3>Màu sắc</h3>
<ul>
<li><strong>Vàng:</strong> màu được dùng nhiều nhất trên bàn thờ ngày Tết (cúc vàng, lay ơn vàng, địa lan vàng) – trang nghiêm, sáng sủa.</li>
<li><strong>Đỏ:</strong> tượng trưng may mắn, không khí Tết (lay ơn đỏ, hồng đỏ, đồng tiền đỏ). Một bình đỏ đặt cạnh một bình vàng rất được ưa chuộng.</li>
<li><strong>Trắng:</strong> thanh khiết, nhẹ nhàng (cúc trắng, huệ, cát tường trắng). Có nhà ngại bình toàn trắng ngày Tết vì giống hoa tang – nên phối thêm vàng hoặc đỏ.</li>
<li><strong>Tím, xanh tím:</strong> dễ tạo cảm giác trầm buồn; nếu thích thì chỉ dùng làm điểm xen giữa màu sáng.</li>
</ul>
<p>Muốn hiểu thêm ý nghĩa từng màu, xem bài <a href="/y-nghia-mau-hoa/">ý nghĩa màu hoa khi tặng</a>.</p>
<h3>Số bông, số cành</h3>
<p>Theo quan niệm dân gian, số lẻ (1, 3, 5, 7, 9) là số dương, được xem là may mắn hơn, nên hoa thờ thường được cắm theo số lẻ. Về mặt bố cục, nhóm hoa số lẻ cũng trông tự nhiên hơn. Cách làm thực tế:</p>
<ul>
<li>Bình lay ơn nhỏ: 5, 7 hoặc 9 cành; bình lớn cho bàn thờ rộng: 11–21 cành.</li>
<li>Bình cúc đại đóa: 5, 7 hoặc 9 bông, bông to nhất ở giữa.</li>
<li>Nếu có hai bình đặt đối xứng, cố gắng làm <strong>hai bình giống nhau</strong> về loại hoa, chiều cao và số cành để bàn thờ cân đối.</li>
</ul>'''),
        ('chon-mua', 'Cách chọn hoa thờ khi mua: độ nụ, cuống, lá', '''
<p>Hoa thờ cần đẹp đúng mùng 1 và giữ được qua mùng, nên chọn <strong>độ nụ</strong> quan trọng hơn chọn bông đang nở đẹp nhất trên sạp. Thời điểm mua lẻ hợp lý là khoảng 26–28 tháng Chạp (2–4/2/2027); nhà ở nơi nóng (miền Nam, miền Trung) nên mua nụ chặt hơn vì hoa nở nhanh hơn ở Đà Lạt nhiều.</p>
<table>
<tr><th>Loại hoa</th><th>Độ nụ nên chọn</th><th>Dấu hiệu hoa tươi</th><th>Dấu hiệu nên bỏ qua</th></tr>
<tr><td>Lay ơn</td><td>Vài nụ dưới cùng vừa hé màu, phần lớn nụ còn xanh chặt</td><td>Cành thẳng, cứng; nụ mẩy, đều; lá xanh</td><td>Nụ dưới đã nở bung, nụ trên teo; gốc thâm, nhớt</td></tr>
<tr><td>Cúc đại đóa / cúc lưới</td><td>Cánh ngoài đã duỗi, tâm bông còn chặt</td><td>Cổ bông cứng; lá xanh, không héo rũ; cánh không thâm mép</td><td>Tâm bông đã lộ nhụy; lá vàng, có đốm nấm</td></tr>
<tr><td>Lily</td><td>Nụ đã lên màu nhưng chưa nở (1–2 nụ hé là vừa)</td><td>Nụ mập, bóng; lá xanh tới gốc</td><td>Nụ có vết bầm, đốm nâu; lá vàng phía dưới</td></tr>
<tr><td>Hồng</td><td>Nụ đã hé đầu, đài đã tách khỏi bông</td><td>Cổ bông cứng, bóp nhẹ thấy chắc</td><td>Cánh ngoài thâm, bông mềm nhũn; cổ cong gục</td></tr>
<tr><td>Đồng tiền</td><td>Bông vừa nở, hàng nhụy ngoài cùng mới xòe</td><td>Cuống cứng, thẳng; cánh dày</td><td>Cuống mềm, gục; cánh xoăn, mỏng</td></tr>
<tr><td>Địa lan</td><td>Vài bông dưới đã nở, phần trên còn nụ</td><td>Cánh dày, bóng; không rụng nụ</td><td>Bông dưới đã nhăn, đổi màu; nụ vàng rụng</td></tr>
</table>
<ul>
<li><strong>Kiểm tra gốc:</strong> lật bó hoa xem gốc – gốc tươi, màu sáng, không nhớt, không có mùi hôi.</li>
<li><strong>Kiểm tra nấm bệnh:</strong> thời tiết Đà Lạt mùa Tết có thể nắng gắt ban ngày, sương dày ban đêm, dễ phát sinh nấm. Tránh bó có lá đốm, cánh có chấm nâu.</li>
<li><strong>Mua dư một chút:</strong> mua thêm vài cành hoa phụ (cúc chùm, cẩm chướng) để thay vào mùng 3–4 khi vài bông đầu tiên tàn.</li>
</ul>
<p>Xem thêm bảng chọn hoa theo từng loại trong bài <a href="/cach-chon-hoa-tuoi-lau/">cách chọn hoa tươi và chăm hoa cắt cành lâu tàn</a>.</p>'''),
        ('binh-vi-tri', 'Chọn bình và vị trí đặt trên bàn thờ', '''
<ul>
<li><strong>Bình nặng, đáy vững:</strong> bàn thờ kê cao, bình đổ là rất khó xử lý. Với lay ơn, lily, dùng bình sứ, bình đồng hoặc bình gốm nặng; có thể cho sỏi hoặc vài viên đá vào đáy bình.</li>
<li><strong>Chiều cao hợp lý:</strong> bình hoa không được che khuất bát hương, di ảnh, bài vị. Với bàn thờ hẹp, chọn bình thấp cắm cúc tròn thay vì bình lay ơn cao.</li>
<li><strong>Miệng bình vừa phải:</strong> miệng hẹp giữ cành lay ơn đứng thẳng; miệng rộng hợp cúc, nhưng cần đan vài dải băng keo thành ô lưới để giữ hoa.</li>
<li><strong>Vị trí:</strong> nhiều gia đình miền Bắc theo nếp “đông bình tây quả” – bình hoa đặt phía đông, mâm ngũ quả phía tây (cách xác định hướng mỗi nhà hiểu một khác); nhiều nhà khác đặt hai bình đối xứng hai bên bát hương. Cứ theo cách nhà mình vẫn làm.</li>
<li><strong>Tránh xa nguồn nóng và lửa:</strong> giữ hoa, lá cách xa đèn dầu, nến, chân nhang ít nhất một gang tay; lá khô, giấy gói hoa sót lại rất dễ bắt lửa.</li>
<li><strong>Đừng để hoa chạm mâm quả:</strong> trái cây chín thải ra khí ethylene làm hoa nhạy cảm (cẩm chướng, lily, hồng, mõm sói) mau tàn, rụng nụ. Nếu bình hoa và mâm quả buộc phải gần nhau, ưu tiên cúc, lay ơn và bỏ ngay trái nào chín nẫu.</li>
</ul>'''),
        ('cach-cam', 'Cách cắm bình hoa thờ từng bước', '''
<h3>Bước 1 – Sơ chế hoa (làm ngay khi mua về)</h3>
<ol>
<li>Tháo giấy, dây buộc; tuốt sạch lá ở phần thân sẽ ngập nước (lá ngâm nước rất nhanh thối, làm nước đục và hoa mau tàn).</li>
<li>Cắt lại gốc khoảng 2–3 cm bằng dao, kéo thật sắc, tốt nhất là cắt khi gốc đang ngập trong chậu nước; cắt vát để gốc không nằm áp sát đáy bình.</li>
<li>Ngâm hoa vào xô nước sạch, hơi ấm (khoảng nhiệt độ nước tắm) rồi để nguội tự nhiên, cho hoa ngậm nước vài giờ trước khi cắm.</li>
<li>Rửa bình thật sạch bằng nước rửa chén, tráng kỹ – vi khuẩn sót lại trong bình là thủ phạm chính làm tắc mạch dẫn nước của cành hoa.</li>
</ol>
<h3>Bước 2 – Bình lay ơn đứng (bình thờ truyền thống)</h3>
<ol>
<li>Cắm một cành cao nhất ở giữa làm “cành tâm”, chiều cao phần hoa trên miệng bình khoảng 1,5–2 lần chiều cao bình.</li>
<li>Cắm bốn cành dài bằng nhau ở bốn phía, hơi nghiêng ra ngoài để định độ xòe.</li>
<li>Cắm tiếp từng cặp cành đối xứng qua cành tâm, mỗi lớp thấp dần về phía miệng bình. Bàn thờ sát tường thì mặt trước làm dày, mặt sau thưa hơn.</li>
<li>Che miệng bình bằng cúc vàng hoặc vài cành lá phụ.</li>
<li>Mẹo chỉnh dáng: cành cắm thẳng thì đầu bông thẳng; cành cắm xiên thì đầu bông tự cong ngược lên sau một hai ngày – tính trước để bình không bị “gãy dáng”.</li>
</ol>
<h3>Bước 3 – Bình cúc tròn (bàn thờ hẹp, bình thấp)</h3>
<ol>
<li>Đan băng keo trong thành ô lưới trên miệng bình.</li>
<li>Cắm bông to nhất ở giữa, cao hơn một chút; các bông còn lại thấp dần, tạo khối tròn như nửa quả cầu.</li>
<li>Điểm xen vài bông đỏ (hồng, đồng tiền, cẩm chướng) nếu muốn bình tươi hơn; chèn lá vào khe hở.</li>
</ol>
<h3>Cắm bằng nước hay xốp?</h3>
<p>Bình thờ nên <strong>cắm thẳng vào nước</strong> khi có thể: dễ thay nước, dễ cắt lại gốc, hoa hút nước tốt hơn. Bình lớn trăm cành có thể cần xốp cắm hoa để giữ dáng; khi đó phải ngâm xốp cho ngấm đẫm nước từ trước, châm nước bằng bình vòi dài mỗi ngày để không làm xê dịch cành. Ở Festival Hoa Đà Lạt, nhiều nghệ nhân đã thay xốp bằng ống nước nhỏ cho từng cành – cách làm vừa giữ hoa tươi vừa giảm rác khó phân hủy.</p>
<p>Chi tiết thêm các mẫu bình: xem <a href="/cach-cam-binh-hoa-tet/">cách cắm bình hoa Tết bằng hoa Đà Lạt</a> và <a href="/la-phu-cam-hoa-da-lat/">lá phụ cắm hoa</a>.</p>'''),
        ('giu-ben', 'Giữ hoa bàn thờ tươi qua mùng: kế hoạch theo ngày', '''
<p>Hiếm có bình hoa cắt cành nào đẹp liền từ 27 tháng Chạp đến rằm tháng Giêng. Cách hợp lý là lên kế hoạch <strong>cắm một lần, thay bổ sung một lần</strong>:</p>
<table>
<tr><th>Thời điểm (Tết Đinh Mùi)</th><th>Việc nên làm</th></tr>
<tr><td>26–28 tháng Chạp (2–4/2/2027)</td><td>Mua hoa đúng độ nụ, sơ chế, ngâm nước rồi cắm bình. Lay ơn cắm khoảng 27–28 Tết thường nở rộ đúng mùng 1.</td></tr>
<tr><td>29 tháng Chạp – tất niên (5/2)</td><td>Kiểm tra lại dáng bình, châm đầy nước, tỉa nhị lily vừa nở.</td></tr>
<tr><td>Mùng 1 – mùng 3 (6–8/2)</td><td>Mỗi ngày châm nước; 1–2 ngày thay nước một lần, cắt lại gốc 1–2 cm; ngắt bông tàn ở dưới cành lay ơn.</td></tr>
<tr><td>Mùng 3 – mùng 4 (8–9/2)</td><td>Lay ơn thường bắt đầu tàn. Rút cành tàn, bổ sung cúc hoặc cành mới; bình cúc, địa lan thường vẫn đẹp.</td></tr>
<tr><td>Trước rằm tháng Giêng (20/2)</td><td>Cắm bình mới cho ngày rằm – lúc này hoa đã hết “giá Tết”, dễ mua hơn.</td></tr>
</table>
<h3>Mẹo điều chỉnh tốc độ nở</h3>
<ul>
<li><strong>Hoa nở chậm, sợ không kịp mùng 1:</strong> dùng nước ấm, để bình ở chỗ sáng, ấm hơn một chút.</li>
<li><strong>Hoa nở nhanh quá:</strong> thêm vài viên đá lạnh vào nước, đưa bình vào chỗ mát về đêm (nếu bình nhỏ, di chuyển được), tránh gió quạt và đèn nóng.</li>
<li><strong>Dùng gói dưỡng hoa:</strong> dưỡng hoa bán sẵn thường gồm đường (nuôi hoa), chất làm chua nước và chất diệt khuẩn – pha đúng liều ghi trên gói. Nếu không có, quan trọng nhất vẫn là bình sạch và thay nước đều.</li>
<li><strong>Hoa bị héo rũ:</strong> rút ra cắt lại gốc trong nước sạch, ngâm ngập phần thân khoảng một tiếng rồi cắm lại. Riêng hồng và cúc đã héo hẳn thì rất khó hồi – nên thay luôn.</li>
</ul>'''),
        ('loi-thuong-gap', 'Lỗi hay gặp và dấu hiệu bình thờ sắp tàn', '''
<table>
<tr><th>Lỗi / dấu hiệu</th><th>Nguyên nhân thường gặp</th><th>Cách xử lý</th></tr>
<tr><td>Nước đục, có mùi sau 1–2 ngày</td><td>Lá ngập nước, bình không rửa sạch</td><td>Tuốt hết lá dưới mực nước, rửa bình, thay nước mới</td></tr>
<tr><td>Cúc vàng lá dù hoa còn đẹp</td><td>Lá cúc thường già trước bông</td><td>Tỉa bỏ lá vàng; bông vẫn chưng tiếp được</td></tr>
<tr><td>Cổ hồng, đồng tiền gục</td><td>Gốc tắc, hoa không hút được nước</td><td>Cắt lại gốc trong nước; đồng tiền cắm nước nông, sạch</td></tr>
<tr><td>Lay ơn cong vẹo</td><td>Cắm nghiêng, đầu cành tự hướng lên sáng</td><td>Cắm thẳng, xoay bình mỗi ngày nếu bình đặt lệch sáng</td></tr>
<tr><td>Phấn vàng dính khăn bàn thờ</td><td>Không tỉa nhị lily</td><td>Tỉa nhị khi bông vừa hé; phấn dính vải thì giũ khô, dùng băng keo thấm, đừng chà nước</td></tr>
<tr><td>Hoa nở hết từ 29 Tết</td><td>Mua bông quá nở, nhà nóng</td><td>Năm sau mua nụ chặt hơn; năm nay bổ sung hoa phụ vào mùng 2–3</td></tr>
<tr><td>Nụ rụng, hoa héo nhanh bất thường</td><td>Đặt sát mâm quả chín, gần đèn nóng</td><td>Dời bình, bỏ trái chín nẫu, che bớt nguồn nóng</td></tr>
<tr><td>Bình đổ</td><td>Bình nhẹ, hoa nặng đầu lệch một phía</td><td>Bình nặng, thêm sỏi đáy, cân đối hoa các phía</td></tr>
</table>
<p>Dấu hiệu nên thay hoa: cánh mỏng dần, mép cánh thâm hoặc trong mờ, bông cúi đầu dù đã thay nước, cánh rụng khi chạm nhẹ. Rút từng bông tàn sớm giúp những bông còn lại trong bình giữ đẹp lâu hơn.</p>'''),
        ('an-toan', 'Lưu ý an toàn khi chưng hoa trên bàn thờ', '''
<ul>
<li><strong>Lửa:</strong> bàn thờ ngày Tết đốt nhang, nến, đèn dầu liên tục. Giữ hoa, lá, giấy gói, ruy băng xa ngọn lửa; không để cành lay ơn cao vươn sát đèn; dọn lá khô rụng quanh bát hương.</li>
<li><strong>Nhà có mèo:</strong> theo cảnh báo của Cục Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) được Đại học Purdue dẫn lại, các loại lily thật (lily thơm, lily châu Á, lily phương Đông…) độc với mèo ở mọi bộ phận, kể cả phấn hoa và nước trong bình. Nhà nuôi mèo nên chọn hoa khác cho bàn thờ, nhất là khi bàn thờ mèo có thể nhảy lên được.</li>
<li><strong>Bình nặng trên cao:</strong> đặt bình xa mép bàn, nhất là nhà có trẻ nhỏ chạy chơi ngày Tết.</li>
<li><strong>Nước tràn:</strong> lót đĩa dưới bình để nước không chảy xuống bàn thờ gỗ, ổ điện của đèn thờ.</li>
</ul>
<p>Muốn chưng hoa lâu dài hơn ngoài bàn thờ, có thể kết hợp thêm hoa chậu như <a href="/cuc-mam-xoi-da-lat/">cúc mâm xôi</a> hay <a href="/lan-ho-diep-da-lat/">lan hồ điệp</a> ở phòng khách. Danh sách đầy đủ các loại hoa Tết năm nay có trong bài <a href="/hoa-tet-da-lat-2027/">Hoa Tết Đà Lạt 2027</a>.</p>'''),
    ],
    faq=[
        ('Bàn thờ ngày Tết nên cắm hoa gì cho bền?', 'Cúc (đại đóa, cúc lưới), địa lan và lay ơn là lựa chọn phổ biến và bền. Cúc và địa lan có thể đẹp hơn một tuần; lay ơn cắm khoảng 27 Tết thường đẹp đến mùng 3–4.'),
        ('Có nên cắm hoa ly lên bàn thờ ngày Tết không?', 'Tùy quan niệm gia đình: một số người kiêng vì chữ ly gợi chia ly, nhưng nhiều nhà vẫn chưng ly bình thường. Nếu dùng, nên tỉa nhị khi bông nở để phấn không rơi, và tránh dùng nếu nhà nuôi mèo vì lily độc với mèo.'),
        ('Hoa thờ nên cắm số bông chẵn hay lẻ?', 'Theo quan niệm dân gian, số lẻ như 3, 5, 7, 9 được xem là may mắn hơn nên hoa thờ thường cắm số lẻ. Nếu có hai bình đối xứng, hai bình nên giống nhau về loại hoa và số cành.'),
        ('Nên mua hoa cắm bàn thờ Tết 2027 vào ngày nào?', 'Khoảng 26–28 tháng Chạp, tức 2–4/2/2027. Năm nay tháng Chạp không có ngày 30, ngày 29 tháng Chạp (5/2/2027) là tất niên. Nhà ở nơi nóng nên chọn hoa còn nụ chặt hơn.'),
        ('Làm sao để bình hoa thờ không bị héo nhanh?', 'Tuốt lá ngập nước, cắt lại gốc, dùng bình sạch, thay nước 1–2 ngày một lần, pha gói dưỡng hoa nếu có, và để bình xa đèn nóng, nhang nến và mâm trái cây chín.'),
        ('Bình hoa thờ và mâm ngũ quả đặt bên nào?', 'Nhiều gia đình miền Bắc theo nếp đông bình tây quả, nhiều nhà khác đặt hai bình đối xứng hai bên bát hương. Không có quy định chung, nên theo cách gia đình mình vẫn làm, chỉ cần tránh để hoa chạm sát trái cây chín.'),
    ],
    sources=[
        ('VnExpress – Chọn hoa Tết mang lại may mắn', 'https://vnexpress.net/chon-hoa-tet-mang-lai-may-man-2936740.html'),
        ('VnExpress – Cách cắm hoa lay ơn chưng Tết (1/2022)', 'https://vnexpress.net/cach-cam-hoa-lay-on-chung-tet-4413017.html'),
        ('VTC News – Lý giải việc một số loài hoa bị kiêng bày lên bàn thờ ngày Tết (1/2025)', 'https://vtcnews.vn/ly-giai-viec-mot-so-loai-hoa-bi-kieng-bay-len-ban-tho-ngay-tet-ar917733.html'),
        ('VTC News – Đà Lạt vào mùa hoa Tết (1/2026)', 'https://vtcnews.vn/da-lat-vao-mua-hoa-tet-ar996860.html'),
        ('Quản Trị Mạng – Hoa cúng cắm bao nhiêu bông?', 'https://quantrimang.com/cuoc-song/hoa-cung-cam-bao-nhieu-bong-187280'),
        ('Báo Lâm Đồng – Festival Hoa: không gian sáng tạo và kết nối (cắm hoa dùng ống nước thay xốp)', 'https://baolamdong.vn/festival-hoa-khong-gian-sang-tao-va-ket-noi-478366.html'),
        ('UMass Amherst Extension – Care for Cut Flowers', 'https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/care-for-cut-flowers'),
        ('Oklahoma State University Extension – The Care and Handling of Cut Flowers', 'https://extension.okstate.edu/fact-sheets/the-care-and-handling-of-cut-flowers.html'),
        ('Purdue University Veterinary Medicine – Lilies pose serious danger to cats', 'https://vet.purdue.edu/news/beautiful-spring-lilies-pose-serious-danger-to-cats.php'),
    ],
    related=[('Cách cắm bình hoa Tết', '/cach-cam-binh-hoa-tet/'), ('Hoa Tết Đà Lạt 2027', '/hoa-tet-da-lat-2027/'), ('Hoa cúc Đà Lạt', '/hoa-cuc-da-lat/')],
)
