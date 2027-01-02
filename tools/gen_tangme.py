from article import build_article
A = dict(
    slug='hoa-tang-me',
    date='2027-01-02',
    title='Hoa tặng mẹ: chọn loài, màu, bó hay chậu theo từng dịp',
    desc='Hoa tặng mẹ dịp sinh nhật, 8/3, 20/10, Ngày của Mẹ, Vu Lan, Tết: chọn loài hoa Đà Lạt, màu, bó hay chậu hợp tuổi mẹ, cách giúp mẹ giữ hoa bền và lưu ý.',
    h1='Hoa tặng mẹ: chọn loài, màu, bó hay chậu cho sinh nhật, 8/3, Vu Lan và Tết',
    lede='Mẹ hiếm khi đòi quà, nên một bó hoa tặng mẹ càng cần <strong>hợp với mẹ</strong> hơn là hợp xu hướng: đúng màu mẹ thích, không bắt mẹ phải loay hoay cắm lại, không quá thơm nồng trong căn nhà nhỏ, và đủ bền để mẹ ngắm được nhiều ngày. Bài này gom lại cách chọn hoa tặng mẹ cho từng dịp trong năm – <strong>sinh nhật, 8/3, 20/10, Ngày của Mẹ, Vu Lan và Tết</strong> – kèm bảng loài hoa Đà Lạt nên chọn, cách quyết định giữa bó hoa, bình cắm sẵn hay hoa chậu, dấu hiệu chọn hoa tươi, mẹo giúp mẹ giữ hoa bền và vài lỗi nhỏ khiến món quà kém trọn vẹn.',
    sections=[
        ('5-cau-hoi', '5 câu hỏi nên nghĩ trước khi mua hoa tặng mẹ', '''
<p>Phần lớn những bó hoa “trật” không phải vì hoa xấu, mà vì người tặng chọn theo ý mình. Trước khi ra chợ hay đặt tiệm, hãy tự trả lời nhanh năm câu sau – chỉ mất một phút nhưng quyết định gần hết món quà:</p>
<ol>
<li><strong>Mẹ thích hoa gì, màu gì?</strong> Nhớ lại loài hoa mẹ hay mua về cúng, hay trồng ngoài hiên, hay khen khi đi chợ. Nhiều bà mẹ Việt quen với hồng, cúc, cẩm chướng, lan; có mẹ lại thích hoa đồng nội nhỏ nhắn như cúc họa mi, baby. Sở thích của mẹ quan trọng hơn mọi quy ước về ý nghĩa hoa.</li>
<li><strong>Mẹ có tiện chăm hoa không?</strong> Mẹ lớn tuổi, đau lưng, mắt kém thì việc tháo bó hoa, tìm bình, cắt gốc, thay nước mỗi ngày là một gánh nặng nhỏ. Lúc đó bình cắm sẵn hoặc hoa chậu dễ tính sẽ hợp hơn một bó hoa to.</li>
<li><strong>Nhà mẹ rộng hay chật, có nuôi mèo không?</strong> Nhà nhỏ, bàn thờ và bàn khách sát nhau thì bó gọn; nhà có mèo thì tuyệt đối tránh lily (xem phần an toàn bên dưới).</li>
<li><strong>Tặng dịp gì?</strong> Sinh nhật và 8/3 thì tươi vui; Vu Lan có nghi thức bông hồng cài áo riêng; Tết thì hoa phải bền qua mấy ngày mùng và hợp không khí gia đình.</li>
<li><strong>Bạn ở gần hay ở xa mẹ?</strong> Ở gần thì tự tay mang đến, có thể cắm giúp mẹ luôn; ở xa thì đặt tiệm gần nhà mẹ, chọn kiểu quà không cần mẹ xử lý gì thêm.</li>
</ol>'''),
        ('theo-dip', 'Hoa tặng mẹ theo từng dịp trong năm', '''
<p>Mỗi dịp có “không khí” riêng, nên loài hoa, màu sắc và kiểu quà cũng nên khác nhau đôi chút. Bảng dưới là gợi ý khởi đầu – bạn có thể đổi loài theo mùa hoa và theo sở thích của mẹ.</p>
<table>
<tr><th>Dịp</th><th>Thời điểm</th><th>Hoa Đà Lạt gợi ý</th><th>Màu hợp</th><th>Kiểu quà</th></tr>
<tr><td>Sinh nhật mẹ</td><td>Theo ngày sinh</td><td><a href="/hoa-hong-da-lat/">hồng</a>, <a href="/hoa-cam-chuong-da-lat/">cẩm chướng</a>, <a href="/hoa-cat-tuong-da-lat/">cát tường</a>, <a href="/hoa-cam-tu-cau-da-lat/">cẩm tú cầu</a></td><td>Hồng phấn, hồng đậm, kem, tím nhạt – hoặc đúng màu mẹ thích</td><td>Bình cắm sẵn, bó vừa kèm bánh</td></tr>
<tr><td>Quốc tế Phụ nữ</td><td>8/3</td><td>Hồng, cẩm chướng, <a href="/hoa-tulip-da-lat/">tulip</a>, <a href="/hoa-mao-luong-da-lat/">mao lương</a></td><td>Hồng, đỏ, cam đào</td><td>Bó hoặc hộp hoa; đặt sớm vì dịp cao điểm</td></tr>
<tr><td>Phụ nữ Việt Nam</td><td>20/10</td><td>Hồng, cát tường, <a href="/hoa-dong-tien-da-lat/">đồng tiền</a>, <a href="/hoa-baby-da-lat/">baby</a></td><td>Hồng, vàng, trắng phối xanh</td><td>Bó hoặc giỏ nhỏ</td></tr>
<tr><td>Ngày của Mẹ</td><td>Chủ nhật thứ hai của tháng 5 (năm 2027 là 9/5)</td><td>Cẩm chướng là hoa truyền thống; thêm hồng, cát tường</td><td>Hồng, đỏ cho mẹ còn sống</td><td>Bó nhỏ, bình cắm sẵn hoặc một chậu hoa</td></tr>
<tr><td>Vu Lan báo hiếu</td><td>Rằm tháng Bảy âm lịch</td><td>Hồng để cài áo; hồng, cúc, <a href="/dia-lan-da-lat/">địa lan</a> để dâng lên bàn thờ, chùa</td><td>Đỏ (còn mẹ), trắng (mẹ đã mất)</td><td>Bông hồng cài áo, bình hoa thờ</td></tr>
<tr><td>Tết Nguyên đán</td><td>Tết Đinh Mùi: mùng 1 là 6/2/2027</td><td><a href="/lan-ho-diep-da-lat/">lan hồ điệp</a>, <a href="/dia-lan-da-lat/">địa lan</a>, <a href="/cuc-mam-xoi-da-lat/">cúc mâm xôi</a>, <a href="/mai-dia-thao-chau-tet/">mai địa thảo</a></td><td>Vàng, đỏ, cam, hồng tươi</td><td>Hoa chậu bền qua mùng, bình hoa phòng khách</td></tr>
<tr><td>Mừng thọ mẹ</td><td>Các tuổi tròn (60, 70, 80…)</td><td>Lan hồ điệp, địa lan, hồng đỏ, <a href="/hoa-cuc-da-lat/">cúc vàng</a></td><td>Vàng, đỏ – màu của may mắn, sống lâu</td><td>Chậu lan hoặc lẵng lớn đặt phòng khách</td></tr>
</table>
<p>Nếu dịp tặng trùng nhiều người cùng mua hoa (8/3, 20/10, Tết), giá hoa và lượng đơn ở tiệm đều tăng; nên đặt trước vài ngày và chốt rõ loài, màu bằng tin nhắn. Bài <a href="/hoa-8-3-tang-gi/">8/3 tặng hoa gì</a> và <a href="/hoa-sinh-nhat-tang-gi/">hoa sinh nhật tặng gì</a> có thêm gợi ý cho những người nhận khác trong nhà.</p>'''),
        ('cam-chuong', 'Cẩm chướng – loài hoa gắn với Ngày của Mẹ', '''
<p>Nếu chỉ được chọn một loài hoa để tặng mẹ, cẩm chướng là lựa chọn “an toàn” nhất, vì cả lý do truyền thống lẫn lý do thực tế.</p>
<h3>Vì sao là cẩm chướng?</h3>
<p>Ngày của Mẹ hiện đại bắt đầu ở Mỹ: năm 1908, bà Anna Jarvis tổ chức buổi lễ đầu tiên để tưởng nhớ mẹ mình và gửi tới đó hàng trăm bông cẩm chướng trắng – loài hoa mẹ bà yêu thích. Đến năm 1914, Tổng thống Woodrow Wilson công bố lấy Chủ nhật thứ hai của tháng 5 làm Ngày của Mẹ. Bà Jarvis giải thích rằng cẩm chướng trắng tượng trưng cho tình mẹ trong sáng, và cánh hoa lâu tàn như tình mẹ không phai. Về sau, nhiều người phân biệt: <strong>cẩm chướng trắng để tưởng nhớ người mẹ đã mất</strong>, còn <strong>cẩm chướng hồng hoặc đỏ dành cho mẹ còn sống</strong>. Ở Việt Nam, ngày này được nhiều gia đình trẻ hưởng ứng, nhất là qua trường học và mạng xã hội.</p>
<h3>Vì sao cẩm chướng hợp với mẹ?</h3>
<ul>
<li><strong>Bền:</strong> cẩm chướng là một trong những loài hoa cắt cành lâu tàn; tài liệu sau thu hoạch của Đại học California Davis ghi nhận hoa được giữ đủ nước và xử lý đúng cách có thể bền rất lâu, còn thiếu nước là nguyên nhân làm hoa nhanh héo nhất.</li>
<li><strong>Ít mùi nồng:</strong> hợp phòng kín, phòng ngủ, người nhạy mùi.</li>
<li><strong>Nhiều màu, dễ phối:</strong> Đà Lạt trồng cả cẩm chướng đơn (bông to, một bông mỗi cành) lẫn cẩm chướng chùm (nhiều bông nhỏ), đủ màu hồng, đỏ, trắng, vàng, cam, tím, viền hai màu.</li>
<li><strong>Dễ mua:</strong> có quanh năm ở chợ hoa và tiệm hoa.</li>
</ul>
<h3>Chọn cẩm chướng tươi</h3>
<p>Với <strong>cẩm chướng đơn</strong>, chọn bông vừa hé, đài hoa xanh chắc, cánh không quăn mép; bông bung hết cỡ thì đẹp hôm nay nhưng chóng tàn. Với <strong>cẩm chướng chùm</strong>, chọn cành có ít nhất một bông đã nở, các bông còn lại đang hé – đây cũng là khuyến nghị của UC Davis. Chi tiết về giống và cách chăm có trong bài <a href="/hoa-cam-chuong-da-lat/">hoa cẩm chướng Đà Lạt</a>.</p>'''),
        ('vu-lan', 'Vu Lan: bông hồng cài áo và hoa dâng mẹ', '''
<p>Ở Việt Nam, mùa Vu Lan (rằm tháng Bảy âm lịch) là dịp đặc biệt nhất để bày tỏ lòng biết ơn cha mẹ, và hoa hồng đóng vai trò trung tâm.</p>
<h3>Nguồn gốc nghi thức bông hồng cài áo</h3>
<p>Nghi thức này bắt nguồn từ đoản văn <em>Bông hồng cài áo</em> của Thiền sư Thích Nhất Hạnh, viết năm 1962 khi ông ở Mỹ rồi gửi về cho các sinh viên Phật tử trong nước. Lễ bông hồng cài áo đầu tiên được tổ chức tại chùa Xá Lợi (Sài Gòn) trong mùa Vu Lan năm đó, và từ đó lan rộng. Theo tư liệu được báo chí dẫn lại:</p>
<table>
<tr><th>Màu hoa cài áo</th><th>Dành cho</th><th>Ghi chú</th></tr>
<tr><td>Đỏ (hoặc hồng)</td><td>Người còn mẹ, còn cha</td><td>Nhắc mình trân trọng khi cha mẹ còn bên cạnh</td></tr>
<tr><td>Trắng</td><td>Người đã mất mẹ, mất cha</td><td>Để tưởng nhớ</td></tr>
<tr><td>Vàng (ở một số chùa)</td><td>Người xuất gia</td><td>Tùy nơi tổ chức; không phải chùa nào cũng dùng</td></tr>
</table>
<p>Chính Thiền sư cũng cho rằng có thể dùng cẩm chướng đỏ thay cho hồng – điều đáng nhớ nếu bạn ở nơi khó mua hoa hồng. Tại một số nơi, người còn cả cha lẫn mẹ cài hai bông.</p>
<h3>Chọn hoa hồng để cài áo</h3>
<ul>
<li><strong>Chọn bông nhỏ hoặc hồng mini, nụ vừa hé:</strong> bông quá to nặng, làm xệ áo; bông nở bung dễ rụng cánh giữa buổi lễ.</li>
<li><strong>Cắt cuống ngắn khoảng 5–7 cm,</strong> tuốt gai và lá dưới, quấn băng keo hoa hoặc giấy bạc quanh cuống để nhựa không dính áo, rồi ghim kim băng.</li>
<li><strong>Cắm vào nước đến sát giờ cài:</strong> hoa cài áo không có nước nên chỉ tươi vài giờ; cắt và quấn càng muộn càng tốt.</li>
<li><strong>Mua cho cả lớp, cả đoàn:</strong> mua nụ hé trước 1 ngày, để nguyên bó trong xô nước mát, sáng hôm sau mới cắt ngắn. Nên mua dư vài bông phòng gãy.</li>
</ul>
<h3>Hoa dâng lên bàn thờ mùa Vu Lan</h3>
<p>Với bình hoa thờ, hồng đỏ, hồng vàng, cúc vàng, cúc trắng, lay ơn, địa lan đều dùng được. Nên chọn hoa tươi, ít phấn, thay nước thường xuyên để bình hoa không bốc mùi. Cách chọn loài và cách cắm bình thờ cho bền có trong bài <a href="/hoa-ban-tho-ngay-tet/">hoa bàn thờ ngày Tết</a> – áp dụng được cho các ngày rằm, lễ trong năm.</p>'''),
        ('loai-hoa', 'Những loài hoa Đà Lạt hợp tặng mẹ', '''
<p>Đà Lạt – Lâm Đồng trồng gần như đủ loài hoa phổ biến trên thị trường, nên bạn có rất nhiều lựa chọn. Bảng dưới so sánh các loài hay được chọn làm quà cho mẹ theo độ bền, mùi hương và điểm cần lưu ý.</p>
<table>
<tr><th>Loài</th><th>Vì sao hợp tặng mẹ</th><th>Độ bền</th><th>Mùi hương</th><th>Lưu ý</th></tr>
<tr><td><a href="/hoa-cam-chuong-da-lat/">Cẩm chướng</a></td><td>Hoa truyền thống Ngày của Mẹ, nhiều màu</td><td>Rất bền</td><td>Nhẹ</td><td>Tránh đặt cạnh trái cây chín (khí ethylene làm hoa cụp)</td></tr>
<tr><td><a href="/hoa-hong-da-lat/">Hồng</a></td><td>Quen thuộc, gắn với Vu Lan, nhiều sắc độ</td><td>Trung bình</td><td>Nhẹ đến thơm tùy giống</td><td>Dễ gục cổ nếu cuống bị nghẽn nước</td></tr>
<tr><td><a href="/hoa-cat-tuong-da-lat/">Cát tường</a></td><td>Dáng mềm, màu nhã (tím, hồng phấn, trắng viền)</td><td>Bền</td><td>Gần như không</td><td>Nụ nhỏ trên cành có thể không nở hết</td></tr>
<tr><td><a href="/hoa-cam-tu-cau-da-lat/">Cẩm tú cầu</a></td><td>Bông to, một cành đã đầy bình</td><td>Trung bình</td><td>Không</td><td>Rất “khát nước”, héo thì ngâm cả bông vào nước</td></tr>
<tr><td><a href="/hoa-lily-da-lat/">Lily (ly)</a></td><td>Sang, thơm, nở nhiều ngày</td><td>Bền</td><td>Thơm nồng</td><td>Độc với mèo; phấn dễ dính áo – ngắt nhụy</td></tr>
<tr><td><a href="/hoa-tulip-da-lat/">Tulip</a></td><td>Lạ mắt, hợp mẹ thích hoa “tây”</td><td>Ngắn đến trung bình</td><td>Không</td><td>Cành tiếp tục dài ra và uốn về phía sáng</td></tr>
<tr><td><a href="/cuc-hoa-mi-da-lat/">Cúc họa mi</a></td><td>Mộc mạc, gợi kỷ niệm cuối thu đầu đông</td><td>Trung bình</td><td>Hăng nhẹ</td><td>Chỉ có theo mùa (khoảng cuối năm)</td></tr>
<tr><td><a href="/lan-ho-diep-da-lat/">Lan hồ điệp chậu</a></td><td>Sang trọng, chưng được nhiều tuần</td><td>Rất bền</td><td>Không</td><td>Tưới ít, không để nắng gắt</td></tr>
<tr><td><a href="/dia-lan-da-lat/">Địa lan chậu</a></td><td>Hợp mừng thọ, Tết</td><td>Rất bền</td><td>Nhẹ (tùy giống)</td><td>Chậu nặng, cần chỗ đặt vững</td></tr>
<tr><td><a href="/hoa-chau-da-lat/">Hoa chậu nhỏ</a> (cúc, calimero, sen đá)</td><td>Mẹ thích trồng cây, tưới cây mỗi sáng</td><td>Nhiều tuần</td><td>Không</td><td>Cần ánh sáng; hỏi mẹ có chỗ đặt không</td></tr>
</table>
<p>Một bó tặng mẹ đẹp thường chỉ cần <strong>một loài hoa chính</strong> (hồng hoặc cẩm chướng) phối <strong>một loài hoa phụ nhỏ</strong> (baby, salem, thạch thảo) và một ít lá. Xem thêm <a href="/la-phu-cam-hoa-da-lat/">lá phụ cắm hoa Đà Lạt</a> để chọn lá nền.</p>'''),
        ('kieu-qua', 'Bó hoa, bình cắm sẵn hay hoa chậu: chọn theo hoàn cảnh của mẹ', '''
<table>
<tr><th>Hoàn cảnh của mẹ</th><th>Nên chọn</th><th>Vì sao</th></tr>
<tr><td>Mẹ lớn tuổi, ngại cắm hoa</td><td>Bình cắm sẵn (bình thấp, đáy rộng) hoặc chậu lan</td><td>Mẹ chỉ việc đặt lên bàn; bình đáy rộng khó đổ</td></tr>
<tr><td>Mẹ thích tự cắm hoa, tự bày bàn thờ</td><td>Bó hoa chưa gói cầu kỳ hoặc vài bó hoa chợ</td><td>Mẹ được vui với việc cắm, phân chia lên bàn khách, bàn thờ</td></tr>
<tr><td>Mẹ thích trồng cây</td><td>Chậu hoa: lan hồ điệp, cúc chậu, calimero, sen đá</td><td>Sống nhiều tuần, mẹ có việc chăm mỗi ngày</td></tr>
<tr><td>Mẹ còn đi làm</td><td>Giỏ hoặc hộp hoa nhỏ giao đến nơi làm</td><td>Đặt ngay lên bàn, không cần bình</td></tr>
<tr><td>Bạn ở xa mẹ</td><td>Đặt tiệm gần nhà mẹ, chọn bình cắm sẵn hoặc chậu</td><td>Hoa tươi hơn gửi đi xa, mẹ không phải xử lý</td></tr>
<tr><td>Mẹ thích giữ kỷ niệm</td><td>Bó nhỏ hoa tươi kèm vài cành hoa bất tử</td><td>Hoa tươi ngắm vài ngày, hoa khô giữ được lâu</td></tr>
</table>
<p><strong>Mẹo nhỏ nhưng được việc:</strong> nếu tặng bó hoa, hãy mang theo (hoặc mua kèm) một chiếc bình vừa cỡ và cắm giúp mẹ luôn. Nhiều bó hoa tặng mẹ héo sớm chỉ vì bị để nguyên giấy gói trên bàn cả buổi, hoặc cắm vào bình quá nhỏ. Muốn tự làm bó hoa cho mẹ, xem <a href="/cach-bo-hoa-tai-nha/">cách tự bó hoa tại nhà</a> và <a href="/cach-cam-hoa-binh-thap/">cách cắm hoa bình thấp</a>.</p>'''),
        ('mau-sac', 'Chọn màu hoa tặng mẹ', '''
<ul>
<li><strong>Hồng phấn, hồng đào:</strong> dịu dàng, biết ơn – màu “mặc định” đẹp cho hầu hết các dịp tặng mẹ.</li>
<li><strong>Đỏ, hồng đậm:</strong> tình cảm đậm đà; hợp Vu Lan (còn mẹ), mừng thọ, Tết.</li>
<li><strong>Vàng, cam:</strong> vui tươi, ấm áp; hợp Tết và mẹ có tính cách sôi nổi.</li>
<li><strong>Tím nhạt, kem:</strong> nhã nhặn, hợp mẹ thích phong cách nhẹ nhàng.</li>
<li><strong>Trắng:</strong> đẹp nhưng nên phối thêm màu khác. Bó hoa toàn trắng, nhất là cúc trắng, với nhiều gia đình Việt gợi không khí tang lễ; riêng dịp Vu Lan, hoa trắng mang ý nghĩa tưởng nhớ mẹ đã mất.</li>
</ul>
<p>Cuối cùng, màu mẹ thích luôn đúng hơn mọi bảng ý nghĩa. Xem thêm <a href="/y-nghia-mau-hoa/">ý nghĩa màu hoa khi tặng</a>.</p>'''),
        ('chon-hoa-tuoi', 'Dấu hiệu chọn hoa tươi khi mua hoa tặng mẹ', '''
<table>
<tr><th>Bộ phận</th><th>Hoa tươi</th><th>Hoa kém, nên tránh</th></tr>
<tr><td>Bông</td><td>Nụ hé, cánh căng, màu đều</td><td>Nở bung hết, mép cánh thâm, cánh ngoài bị tỉa nhiều</td></tr>
<tr><td>Đài, lá</td><td>Xanh, cứng, không vàng úa</td><td>Lá rũ, vàng, có đốm mốc xám</td></tr>
<tr><td>Cuống</td><td>Chắc, vết cắt sáng màu</td><td>Gốc nhớt, thâm đen, có mùi hôi</td></tr>
<tr><td>Nước ngâm ở tiệm</td><td>Trong</td><td>Đục, có mùi – hoa đã ngâm lâu</td></tr>
</table>
<p>Lắc nhẹ bó hoa: nếu cánh rụng lả tả thì hoa đã cũ. Với hồng, bóp nhẹ phần đế bông – chắc tay là còn tươi, mềm nhũn là đã để lâu. Khi đặt tiệm, có thể nhờ tiệm gửi ảnh hoa thật trước khi giao. Các bước chọn và xử lý hoa chi tiết có trong bài trụ <a href="/cach-chon-hoa-tuoi-lau/">chọn hoa tươi và chăm hoa cắt cành lâu tàn</a>.</p>'''),
        ('giu-hoa', 'Giúp mẹ giữ hoa bền lâu', '''
<p>Các trường đại học có chương trình khuyến nông như Purdue, UMass hay NC State đều thống nhất mấy nguyên tắc cơ bản để hoa cắt cành bền: bình sạch, cắt lại gốc, bỏ lá ngập nước, dùng nước sạch có gói dưỡng hoa, đặt hoa nơi mát. Với mẹ, hãy làm sẵn giúp mẹ những bước khó và dặn mẹ những bước dễ:</p>
<ol>
<li><strong>Bạn làm giúp mẹ ngay khi tặng:</strong> tháo giấy gói, cắt chéo gốc 2–3 cm (với hồng nên cắt trong nước), tuốt hết lá sẽ ngập nước, cắm vào bình đã rửa sạch, pha gói dưỡng hoa đi kèm theo hướng dẫn.</li>
<li><strong>Chọn chỗ đặt:</strong> tránh nắng chiếu thẳng, tránh gió quạt, điều hòa thổi trực tiếp, tránh cạnh đĩa trái cây chín và bếp.</li>
<li><strong>Dặn mẹ hai việc:</strong> châm thêm nước mỗi ngày; cứ 2–3 ngày thay nước một lần và cắt bớt gốc một chút.</li>
<li><strong>Nhặt hoa tàn:</strong> bông nào héo thì bỏ sớm để không làm cả bình mau tàn và đỡ bốc mùi.</li>
<li><strong>Với hoa chậu:</strong> viết một tờ giấy nhỏ “tưới khi nào, đặt ở đâu” dán dưới đáy chậu – người lớn tuổi rất hay tưới quá nhiều nước vì sợ cây khô. Lan hồ điệp, sen đá đều chết vì úng nhiều hơn vì khô.</li>
</ol>'''),
        ('luu-y', 'Lưu ý an toàn và những lỗi hay gặp', '''
<ul>
<li><strong>Nhà có mèo – tránh lily:</strong> Cục Quản lý Thực phẩm và Dược phẩm Hoa Kỳ (FDA) cảnh báo mọi phần của cây lily (chi <em>Lilium</em>) và hoa hiên, kể cả phấn hoa và nước trong bình, đều rất nguy hiểm với mèo, có thể gây suy thận. Nếu mẹ nuôi mèo, chọn hồng, cẩm chướng, cát tường thay thế và vẫn nên để bình hoa xa tầm với của thú cưng; theo ASPCA, cẩm chướng có thể gây kích ứng nhẹ đường tiêu hóa ở chó, mèo nếu chúng gặm.</li>
<li><strong>Hoa thơm nồng trong phòng kín:</strong> lily, huệ đặt trong phòng ngủ nhỏ có thể khiến người nhạy mùi khó chịu. Đặt ở phòng khách thoáng hoặc chọn hoa ít mùi.</li>
<li><strong>Phấn hoa lily dính áo, khăn trải bàn:</strong> ngắt nhụy ngay khi hoa vừa nở; nếu phấn dính vải, dùng băng keo dính nhẹ, đừng chà bằng tay ướt.</li>
<li><strong>Bình cao, nặng, dễ đổ:</strong> mẹ lớn tuổi lau dọn hay va phải. Chọn bình thấp, đáy rộng, hoặc bình nhựa, bình gốm nặng đế.</li>
<li><strong>Tặng bó quá to:</strong> đẹp lúc chụp ảnh nhưng mẹ không có bình đủ lớn, phải chia ra nhiều lọ. Bó vừa, chất lượng tốt thường được mẹ quý hơn.</li>
<li><strong>Chọn hoa đã nở bung:</strong> đẹp đúng hôm tặng, hôm sau rụng. Nên có ít nhất một phần hoa còn nụ hé.</li>
<li><strong>Quên thiệp:</strong> một dòng viết tay của con thường được mẹ giữ lâu hơn cả bó hoa.</li>
</ul>'''),
        ('loi-chuc', 'Gợi ý lời nhắn trên thiệp hoa tặng mẹ', '''
<p>Thiệp nhỏ chỉ cần 1–3 câu, viết bằng giọng của chính bạn. Vài gợi ý để sửa theo ý mình:</p>
<ul>
<li><strong>Sinh nhật:</strong> “Chúc mẹ tuổi mới thật khỏe, thật vui. Con thương mẹ!”</li>
<li><strong>8/3, 20/10:</strong> “Gửi mẹ – người phụ nữ con thương nhất. Cảm ơn mẹ vì tất cả.”</li>
<li><strong>Ngày của Mẹ:</strong> “Con biết con ít khi nói ra, nhưng con luôn biết ơn mẹ.”</li>
<li><strong>Vu Lan:</strong> “Mùa Vu Lan này, con chỉ mong mẹ luôn bình an bên con.”</li>
<li><strong>Tết:</strong> “Chúc mẹ năm mới mạnh khỏe, an vui. Tết này con về sớm với mẹ.”</li>
<li><strong>Tặng mẹ chồng, mẹ vợ:</strong> “Kính chúc mẹ năm mới sức khỏe dồi dào, vui vầy bên con cháu.”</li>
</ul>'''),
    ],
    faq=[
        ('Tặng mẹ hoa gì là hợp nhất?', 'Cẩm chướng là lựa chọn truyền thống của Ngày của Mẹ và rất bền; hồng, cát tường cũng dễ hợp. Với mẹ lớn tuổi, chậu lan hồ điệp hoặc bình cắm sẵn thường tiện hơn bó hoa vì mẹ không phải tự cắm. Quan trọng nhất vẫn là đúng loài, đúng màu mẹ thích.'),
        ('Ngày của Mẹ năm 2027 là ngày nào?', 'Ngày của Mẹ theo cách tính phổ biến là Chủ nhật thứ hai của tháng 5; năm 2027 rơi vào ngày 9/5/2027.'),
        ('Vu Lan cài hoa hồng màu gì?', 'Theo nghi thức bông hồng cài áo bắt nguồn từ đoản văn của Thiền sư Thích Nhất Hạnh năm 1962, người còn mẹ cài hoa đỏ (hoặc hồng), người đã mất mẹ cài hoa trắng; một số chùa dùng hoa vàng cho người xuất gia. Có thể dùng cẩm chướng đỏ thay cho hoa hồng.'),
        ('Có nên tặng mẹ hoa trắng không?', 'Có thể, nhưng nên phối thêm hồng, vàng nhạt hoặc xanh lá. Bó hoa toàn trắng, nhất là cúc trắng, với nhiều gia đình Việt gợi không khí tang lễ; riêng mùa Vu Lan, hoa trắng dùng để tưởng nhớ mẹ đã mất.'),
        ('Tặng mẹ bó hoa hay chậu hoa thì tốt hơn?', 'Bó hoa hợp khi bạn trao tận tay và cắm giúp mẹ luôn; chậu hoa như lan hồ điệp, cúc chậu hợp mẹ thích trồng cây và muốn ngắm nhiều tuần. Nếu mẹ lớn tuổi hoặc bạn ở xa, bình cắm sẵn hoặc chậu hoa tiện hơn vì mẹ không phải xử lý gì thêm.'),
        ('Nhà mẹ có nuôi mèo thì tránh hoa gì?', 'Tránh lily (hoa ly) và hoa hiên: FDA cảnh báo mọi phần của cây, kể cả phấn hoa và nước bình, đều rất nguy hiểm với mèo. Nên chọn hồng, cẩm chướng, cát tường và vẫn đặt bình hoa xa tầm với của thú cưng.'),
    ],
    sources=[
        ("History.com – Why carnations are the Mother’s Day flower", 'https://www.history.com/articles/mothers-day-carnations'),
        ('National Park Service – Anna Maria Jarvis', 'https://home.nps.gov/people/anna-maria-jarvis.htm'),
        ('VOV – Hoa hồng đỏ, hoa hồng trắng trong Vu Lan có ý nghĩa gì?', 'https://vov.vn/doi-song/hoa-hong-do-hoa-hong-trang-trong-vu-lan-co-y-nghia-gi-post1326326.vov'),
        ('Plum Village – Thầy shares about “A Rose for Your Pocket”', 'https://plumvillage.org/thay-shares-about-a-rose-for-your-pocket'),
        ('UC Davis Postharvest Technology – Carnation', 'https://postharvest.ucdavis.edu/node/9111'),
        ('Purdue Extension – HO-158: Care of cut flowers', 'https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-158-w.html'),
        ('UMass Extension – Care for cut flowers', 'https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/care-for-cut-flowers'),
        ('NC State Extension – How to Keep Cut Flowers Fresh', 'https://union.ces.ncsu.edu/2022/02/how-to-keep-cut-flowers-fresh'),
        ('U.S. FDA – Lovely Lilies and Curious Cats: A Dangerous Combination', 'https://www.fda.gov/animalveterinary/resourcesforyou/animalhealthliteracy/ucm206751.htm'),
        ('ASPCA – Toxic and Non-Toxic Plants (Carnation)', 'https://www.aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants'),
    ],
    related=[('Hoa cẩm chướng Đà Lạt', '/hoa-cam-chuong-da-lat/'), ('Hoa sinh nhật tặng gì', '/hoa-sinh-nhat-tang-gi/'),
             ('8/3 tặng hoa gì', '/hoa-8-3-tang-gi/'), ('Lan hồ điệp Đà Lạt', '/lan-ho-diep-da-lat/')],
)
