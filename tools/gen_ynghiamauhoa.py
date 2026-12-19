from article import build_article
A = dict(
    slug='y-nghia-mau-hoa',
    date='2026-12-19',
    title='Ý nghĩa màu hoa khi tặng: chọn màu theo dịp, tránh tặng nhầm',
    desc='Ý nghĩa màu hoa khi tặng: đỏ, hồng, trắng, vàng, cam, tím, xanh nói gì; chọn màu theo dịp sinh nhật, cưới, chúc mừng, thăm hỏi, viếng và những màu nên tránh.',
    h1='Ý nghĩa màu hoa khi tặng: chọn màu theo dịp và những trường hợp dễ tặng nhầm',
    lede='Cùng là một bó hồng, màu đỏ nói “anh yêu em”, màu vàng nói “cảm ơn bạn”, còn màu trắng có lúc là lời chúc bình an, có lúc lại hợp với lễ viếng. Hiểu ý nghĩa màu hoa giúp bạn chọn bó hoa đúng lời muốn nói và tránh những tình huống khó xử. Bài này tổng hợp ý nghĩa phổ biến của từng màu, gợi ý màu theo từng dịp và các lưu ý riêng của người Việt.',
    sections=[
        ('luu-y-truoc', 'Trước khi đọc: ý nghĩa màu hoa không phải luật', '''
<p>Ý nghĩa màu hoa là <strong>quan niệm</strong>, thay đổi theo nền văn hóa, vùng miền, thế hệ và cả kỷ niệm riêng của mỗi người. Chính các bài tổng hợp về màu hoa hồng cũng lưu ý rằng thông điệp chỉ mang tính tham khảo, vì quan niệm về màu hoa có thể khác nhau tùy văn hóa, hoàn cảnh và mối quan hệ giữa người tặng với người nhận (FPT Shop). Một người mẹ thích hoa vàng sẽ vui khi nhận hoa vàng, dù sách nói gì.</p>
<p>Vì vậy, nguyên tắc số một: <strong>ưu tiên sở thích của người nhận</strong>. Ý nghĩa màu sắc dưới đây dùng khi bạn chưa biết người nhận thích gì, hoặc muốn bó hoa “nói” thêm một điều.</p>'''),
        ('bang-mau', 'Ý nghĩa phổ biến của từng màu hoa', '''
<table>
<tr><th>Màu</th><th>Ý nghĩa thường gặp</th><th>Hợp dịp</th><th>Cẩn thận khi</th></tr>
<tr><td>Đỏ</td><td>Tình yêu nồng nhiệt, đam mê; may mắn, sung túc (theo quan niệm Á Đông)</td><td>Valentine, kỷ niệm ngày cưới, Tết, khai trương</td><td>Tặng đồng nghiệp, bạn bè khác giới (hồng đỏ dễ bị hiểu là tỏ tình)</td></tr>
<tr><td>Hồng phấn, hồng nhạt</td><td>Dịu dàng, trìu mến, biết ơn; tình cảm mới chớm</td><td>Tặng mẹ, cô giáo, bạn gái, 8/3, 20/10, sinh nhật</td><td>Hầu như không có</td></tr>
<tr><td>Hồng đậm</td><td>Lời cảm ơn sâu sắc, ngưỡng mộ</td><td>Cảm ơn, chúc mừng thành công</td><td>—</td></tr>
<tr><td>Trắng</td><td>Trong sáng, thuần khiết, chân thành, bình an; khởi đầu mới</td><td>Cưới hỏi (kết hợp màu khác), chúc bình an, thăm hỏi nhẹ nhàng</td><td>Bó hoa toàn trắng, nhất là cúc trắng, dễ gợi lễ tang với nhiều người Việt</td></tr>
<tr><td>Vàng</td><td>Niềm vui, tình bạn, năng lượng tích cực; sung túc ngày Tết</td><td>Tặng bạn bè, chúc mừng, Tết (cúc vàng, lan vàng, mai)</td><td>Một số người Việt liên tưởng cúc vàng với bàn thờ; trong tình yêu, hồng vàng đôi khi bị hiểu là “ghen”</td></tr>
<tr><td>Cam</td><td>Nhiệt huyết, hứng khởi, thành công</td><td>Khai trương, chúc mừng tốt nghiệp, lên chức</td><td>—</td></tr>
<tr><td>Tím</td><td>Thủy chung, lãng mạn, mơ mộng; “tình yêu từ cái nhìn đầu tiên”</td><td>Tặng người yêu, bạn đời; người thích sự khác biệt</td><td>Tặng người thân trong gia đình (dễ mang sắc thái lãng mạn)</td></tr>
<tr><td>Xanh dương (cẩm tú cầu, thạch thảo…)</td><td>Bình yên, tin cậy, điều hiếm có</td><td>Tặng người thích sự nhẹ nhàng, tân gia</td><td>Hồng xanh trên thị trường thường là hoa nhuộm</td></tr>
<tr><td>Xanh lá (lá, cát tường xanh, cúc xanh)</td><td>Tươi mới, sức khỏe, hy vọng</td><td>Thăm người ốm, tân gia, chúc mừng</td><td>—</td></tr>
</table>
<p>Các ý nghĩa của hoa hồng theo màu ở trên được nhiều bài tổng hợp nhắc tới: hồng đỏ là tình yêu nồng cháy, hồng trắng là sự tinh khiết, chân thành, hồng hồng là dịu dàng và biết ơn, hồng vàng là tình bạn và niềm vui (Quản Trị Mạng, Hoàng Hà Mobile, FPT Shop).</p>'''),
        ('loai-hoa', 'Ý nghĩa thường gặp của một số loài hoa Đà Lạt', '''
<p>Ngoài màu sắc, mỗi loài hoa cũng mang những “lời nhắn” quen thuộc trong cách tặng hoa của người Việt. Đây là các ý nghĩa phổ biến, dùng để tham khảo khi chọn hoa:</p>
<table>
<tr><th>Loài hoa</th><th>Ý nghĩa thường được nhắc tới</th><th>Hay tặng khi</th></tr>
<tr><td>Hồng</td><td>Tình yêu, sự trân trọng (tùy màu)</td><td>Gần như mọi dịp</td></tr>
<tr><td>Cẩm chướng</td><td>Tình mẫu tử, lòng biết ơn</td><td>Tặng mẹ, thầy cô, Ngày của Mẹ</td></tr>
<tr><td>Cát tường</td><td>May mắn, tốt lành (đúng như tên gọi)</td><td>Cưới hỏi, chúc mừng, khai trương</td></tr>
<tr><td>Đồng tiền</td><td>Tài lộc, niềm vui, sự tươi tắn</td><td>Khai trương, Tết, chúc mừng</td></tr>
<tr><td>Hướng dương</td><td>Lạc quan, hướng về phía trước, trung thành</td><td>Tốt nghiệp, động viên, sinh nhật bạn bè</td></tr>
<tr><td>Baby</td><td>Tình yêu trong sáng, ngây thơ</td><td>Phối kèm bó hồng, hoa cưới</td></tr>
<tr><td>Lan (hồ điệp, địa lan)</td><td>Sang trọng, thanh cao, phú quý</td><td>Tết, tân gia, biếu người lớn tuổi</td></tr>
<tr><td>Lay ơn</td><td>Thăng tiến, may mắn (dáng vươn cao)</td><td>Tết, khai trương, bàn thờ</td></tr>
<tr><td>Cúc</td><td>Trường thọ, an lành (cúc vàng ngày Tết); tưởng nhớ (cúc trắng)</td><td>Tết, viếng (cúc trắng)</td></tr>
<tr><td>Thạch thảo</td><td>Sự chờ đợi, thủy chung</td><td>Tặng người yêu, bạn đời</td></tr>
</table>
<p>Khi một bó hoa có cả loài và màu “nói” cùng một ý – ví dụ cẩm chướng hồng tặng mẹ, cát tường trắng hồng cho đám cưới, đồng tiền đỏ cam cho khai trương – thông điệp sẽ rõ ràng và dễ cảm nhận nhất.</p>'''),
        ('theo-dip', 'Chọn màu hoa theo từng dịp', '''
<h3>Sinh nhật</h3>
<p>Màu tươi vui: hồng, vàng, cam, phối nhiều màu. Tặng người yêu thì hồng đỏ hoặc tím; tặng bạn bè, đồng nghiệp thì vàng, cam, hồng nhạt. Tránh bó toàn trắng hoặc toàn cúc.</p>
<h3>Tặng mẹ, cô giáo (8/3, 20/10, 20/11)</h3>
<p>Hồng phấn, hồng đậm (biết ơn), vàng, kem; hoa cẩm chướng, cát tường, đồng tiền, hồng. Các bài tổng hợp cũng khuyên tránh hoa đỏ, tím mang sắc thái lãng mạn khi tặng người thân trong gia đình (Hoàng Hà Mobile).</p>
<h3>Valentine, kỷ niệm ngày cưới</h3>
<p>Đỏ là lựa chọn kinh điển; hồng phấn cho tình yêu mới; tím cho sự thủy chung. Hoa hồng đỏ vẫn là món quà quen thuộc nhất dịp 14/2.</p>
<h3>Cưới hỏi</h3>
<p>Trắng, kem, hồng phấn cho hoa cô dâu; đỏ, hồng cho hoa bàn thờ gia tiên. Xem thêm bài <a href="/hoa-cuoi-da-lat/">hoa cưới bằng hoa Đà Lạt</a>.</p>
<h3>Khai trương, chúc mừng, lên chức, tốt nghiệp</h3>
<p>Đỏ, vàng, cam – màu của may mắn, thành công và năng lượng. Hồng môn đỏ, hướng dương, đồng tiền, lan vàng là những lựa chọn phổ biến.</p>
<h3>Thăm người ốm</h3>
<p>Màu nhẹ, tươi: vàng nhạt, hồng nhạt, xanh lá, trắng phối màu khác. Chọn hoa <strong>ít mùi, ít phấn</strong> (hồng, cát tường, đồng tiền) và bó gọn; nhiều bệnh viện hạn chế hoa trong phòng bệnh nên hỏi trước. Tránh bó toàn trắng.</p>
<h3>Tân gia</h3>
<p>Hoa chậu hoặc bình hoa màu vàng, đỏ, hồng tượng trưng cho sung túc; cây hoa sống lâu như lan, hồng môn chậu rất hợp.</p>
<h3>Chia buồn, viếng tang</h3>
<p>Màu trang nhã: <strong>trắng</strong> (cúc trắng, lily trắng, hồng trắng), tím nhạt, xanh nhạt; có nơi dùng vàng. Tránh màu đỏ, cam rực rỡ.</p>
<h3>Xin lỗi, làm lành</h3>
<p>Hồng trắng hoặc hồng nhạt – thông điệp chân thành, mong được tha thứ; tránh màu quá rực rỡ.</p>'''),
        ('luu-y-viet-nam', 'Lưu ý riêng khi tặng hoa ở Việt Nam', '''
<ul>
<li><strong>Cúc trắng</strong> gần như gắn với lễ tang, giỗ chạp ở nhiều gia đình. Dù cúc trắng rất đẹp, hãy tránh tặng trong dịp vui, nhất là cho người lớn tuổi.</li>
<li><strong>Cúc vàng</strong> vừa là hoa Tết (cúc mâm xôi, cúc đại đóa) vừa là hoa bàn thờ quen thuộc – tặng người lớn tuổi dịp sinh nhật nên phối thêm màu khác.</li>
<li><strong>Hoa đỏ, vàng ngày Tết</strong> được chuộng vì tượng trưng cho may mắn, phú quý; hoa toàn trắng ngày Tết thường ít được chọn.</li>
<li><strong>Tặng hoa cho người khác giới</strong> trong công việc: chọn màu trung tính (vàng, cam, hồng nhạt, trắng phối màu), tránh bó hồng đỏ.</li>
<li>Ở mỗi vùng, mỗi gia đình có thể có kiêng kỵ riêng – khi tặng người lớn tuổi hoặc gia đình chưa quen, chọn màu an toàn như hồng, vàng phối nhiều màu.</li>
</ul>'''),
        ('so-luong', 'Còn số lượng bông thì sao?', '''
<p>Nhiều người quan tâm cả <strong>số bông</strong> (1 bông, 9 bông, 99 bông…). Ý nghĩa số lượng chủ yếu là quan niệm từ các trang quà tặng và thay đổi tùy nơi, nên đừng quá câu nệ. Vài điểm thực tế: bó lẻ (1, 3, 5, 7, 9, 11 bông) dễ cắm cân đối; người Việt thường tránh tặng hoa với con số mà gia đình người nhận kiêng; với bó lớn, sự tươi và cách bó quan trọng hơn con số.</p>'''),
        ('meo-chon', 'Mẹo chọn bó hoa “nói đúng ý”', '''
<ol>
<li><strong>Hỏi khéo người thân của người nhận</strong> về màu và loài hoa họ thích – luôn hiệu quả hơn tra ý nghĩa.</li>
<li><strong>Phối 2–3 màu</strong> thay vì một màu khi không chắc: vừa an toàn, vừa đẹp hơn trong ảnh.</li>
<li><strong>Kèm thiệp</strong> vài dòng – lời nhắn rõ ràng hơn mọi ý nghĩa màu sắc.</li>
<li>Chọn hoa <strong>còn tươi, nở vừa độ</strong> để người nhận chưng được lâu (xem <a href="/cach-chon-hoa-tuoi-lau/">cách chọn hoa tươi lâu</a>).</li>
<li>Với người nhận ở xa, chọn loài bền khi vận chuyển như hồng, cát tường, cúc, lan (xem <a href="/gui-hoa-da-lat-di-xa/">gửi hoa Đà Lạt đi xa</a>).</li>
</ol>'''),
    ],
    faq=[
        ('Tặng hoa màu gì cho người yêu?', 'Màu đỏ là lựa chọn kinh điển cho tình yêu nồng nhiệt; hồng phấn hợp tình yêu mới chớm; tím mang ý nghĩa thủy chung, lãng mạn. Tuy vậy, màu người yêu thích luôn là lựa chọn tốt nhất.'),
        ('Có nên tặng hoa màu trắng không?', 'Hoa trắng mang ý nghĩa trong sáng, chân thành, bình an và rất hợp hoa cưới khi phối màu khác. Tuy nhiên bó hoa toàn trắng, nhất là cúc trắng, dễ gợi lễ tang với nhiều người Việt, nên tránh trong dịp vui.'),
        ('Hoa hồng vàng có ý nghĩa gì?', 'Hồng vàng thường tượng trưng cho tình bạn, niềm vui và năng lượng tích cực, hợp tặng bạn bè, đồng nghiệp. Trong tình yêu, có người hiểu hồng vàng là ghen tuông nên ít dùng tặng người yêu.'),
        ('Tặng hoa màu gì cho mẹ, cô giáo?', 'Hồng phấn, hồng đậm (lòng biết ơn), vàng, kem là những màu phù hợp; các loài như cẩm chướng, cát tường, đồng tiền, hồng đều đẹp. Nên tránh màu đỏ, tím đậm mang sắc thái lãng mạn.'),
        ('Viếng tang nên dùng hoa màu gì?', 'Thường dùng màu trang nhã như trắng (cúc trắng, lily trắng, hồng trắng), tím nhạt, xanh nhạt; tránh màu đỏ, cam rực rỡ.'),
        ('Thăm người ốm nên tặng hoa gì?', 'Chọn màu nhẹ, tươi như vàng nhạt, hồng nhạt, xanh lá; hoa ít mùi, ít phấn như hồng, cát tường, đồng tiền; bó gọn. Nên hỏi trước vì nhiều bệnh viện hạn chế hoa trong phòng bệnh.'),
    ],
    sources=[
        ('FPT Shop – Ý nghĩa màu sắc của hoa hồng qua 12 gam màu', 'https://fptshop.com.vn/tin-tuc/for-gamers/y-nghia-mau-sac-cua-hoa-hong-218398'),
        ('Quản Trị Mạng – Ý nghĩa màu sắc của hoa hồng', 'https://quantrimang.com/cuoc-song/y-nghia-mau-sac-cua-hoa-hong-179359'),
        ('Hoàng Hà Mobile – Ý nghĩa hoa hồng theo màu sắc và người nhận', 'https://hoanghamobile.com/tin-tuc/?p=476860'),
        ('Điện Máy Xanh – Ý nghĩa hoa hồng ngày Valentine', 'https://www.dienmayxanh.com/kinh-nghiem-hay/hieu-ro-y-nghia-hoa-hong-giup-ban-chinh-phuc-nang-1321035'),
    ],
    related=[('Hoa cưới bằng hoa Đà Lạt', '/hoa-cuoi-da-lat/'), ('Hoa hồng Đà Lạt', '/hoa-hong-da-lat/'), ('Hoa cẩm chướng Đà Lạt', '/hoa-cam-chuong-da-lat/')],
)
