from article import build_article
A = dict(
    slug='hoa-tot-nghiep',
    date='2026-12-29',
    title='Hoa tặng tốt nghiệp: chọn bó, màu và giữ hoa đẹp khi chụp ảnh',
    desc='Hoa tặng tốt nghiệp: loài hoa bền khi cầm ngoài trời, chọn màu lên ảnh đẹp, cỡ bó theo người tặng, cách giữ hoa tươi suốt buổi lễ và lỗi hay gặp.',
    h1='Hoa tặng tốt nghiệp: chọn loài, chọn màu, cỡ bó và cách giữ hoa tươi suốt buổi chụp ảnh',
    lede='Một bó hoa tốt nghiệp phải chịu nhiều thử thách hơn bó hoa tặng sinh nhật hay ngày lễ: nó rời khỏi nước từ sáng, được cầm trên tay hàng giờ, phơi dưới nắng sân trường, chuyền qua nhiều người để chụp ảnh, rồi mới về tới bình. Vì vậy chọn <strong>hoa tặng tốt nghiệp</strong> không chỉ là chọn hoa đẹp hay hợp ý nghĩa, mà là chọn <strong>loài chịu được việc thiếu nước vài giờ</strong>, <strong>màu nổi trên ảnh</strong> và <strong>cỡ bó vừa tay</strong> người nhận. Bài này gom kinh nghiệm chọn hoa Đà Lạt cho dịp tốt nghiệp đại học, cao đẳng, phổ thông: loài nào bền, màu nào lên ảnh, bó cỡ nào hợp với từng người tặng, chuẩn bị từ hôm trước ra sao để hoa còn tươi lúc bấm máy, và chăm thế nào sau buổi lễ để giữ kỷ niệm được lâu. Các mẹo chăm hoa được tổng hợp từ tài liệu khuyến nông của các đại học Mỹ (UMass, Mississippi State, Illinois, Oklahoma State), viết lại cho phù hợp với hoa và thời tiết nước mình.',
    sections=[
        ('khac-biet', 'Hoa tốt nghiệp khác hoa tặng thường ở điểm nào', '''
<p>Lễ tốt nghiệp ở nước mình không dồn vào một mùa: nhiều trường đại học tổ chức nhiều đợt trong năm, chẳng hạn Đại học Bách khoa Hà Nội trao bằng cho gần 3.500 tân kỹ sư, cử nhân trong hai ngày 26–27/9/2026 (theo Tuổi Trẻ). Mùa hè có lễ ra trường của học sinh cuối cấp, cuối năm và đầu năm cũng có các đợt trao bằng. Dù vào mùa nào, bó hoa tốt nghiệp thường gặp những điều kiện sau:</p>
<ul>
<li><strong>Thiếu nước trong nhiều giờ.</strong> Hoa được trao lúc sáng, nhưng phải đến chiều tối mới về tới bình. Loài hút nước mạnh, cánh mỏng sẽ rũ trước.</li>
<li><strong>Nắng và nóng.</strong> Lễ thường diễn ra ngoài sân, hội trường đông người. Tài liệu của Đại học Mississippi State nhắc rất rõ: giữ hoa mát, tránh nắng trực tiếp và <strong>không bao giờ để hoa trong xe nóng</strong>.</li>
<li><strong>Cầm, chuyền tay và chụp ảnh liên tục.</strong> Bó phải gọn, nhẹ, không rụng cánh, không làm bẩn áo.</li>
<li><strong>Người nhận nhận rất nhiều bó.</strong> Tân cử nhân có thể ôm năm bảy bó cùng lúc. Bó to, nặng chưa chắc được cầm lên ảnh; bó gọn, màu nổi bật lại được chụp nhiều nhất.</li>
</ul>
<p>Nói ngắn gọn: hoa tốt nghiệp cần <strong>bền ngoài nước, màu sáng rõ, cỡ vừa tay</strong>. Phần dưới đi lần lượt từng điểm.</p>'''),
        ('loai-hoa', 'Loài hoa Đà Lạt nào hợp tặng tốt nghiệp', '''
<p>Bảng dưới so sánh các loài hoa Đà Lạt hay dùng cho bó tốt nghiệp, xét theo độ chịu cầm ngoài nước, độ lên ảnh và điểm cần để ý. Số ngày cắm bình là mốc tham khảo trong điều kiện chăm đúng, lấy theo tài liệu của Đại học Mississippi State với những loài có số liệu; thực tế phụ thuộc độ tươi lúc mua.</p>
<table>
<tr><th>Loài hoa</th><th>Chịu cầm ngoài nước</th><th>Lên ảnh</th><th>Cắm bình sau lễ</th><th>Cần để ý</th></tr>
<tr><td><a href="/hoa-huong-duong-da-lat/">Hướng dương</a></td><td>Khá; lá héo trước bông</td><td>Rất nổi, vàng rực, bông to</td><td>Khoảng 5–10 ngày</td><td>Bông nặng, bó nhiều cành sẽ nặng tay; tước bớt lá để đỡ mất nước</td></tr>
<tr><td><a href="/hoa-hong-da-lat/">Hồng</a></td><td>Khá nếu chọn cổ bông cứng</td><td>Đẹp, sang, nhiều màu</td><td>Tùy độ tươi lúc mua; chăm đúng được khoảng một tuần</td><td>Dễ gục cổ nếu mua hồng đã mềm cổ; khó cứu khi đã héo</td></tr>
<tr><td><a href="/hoa-cat-tuong-da-lat/">Cát tường</a></td><td>Tốt</td><td>Mềm mại, hợp ảnh tông pastel</td><td>Khoảng 10–15 ngày</td><td>Cánh mỏng dễ dập nếu bó ép chặt</td></tr>
<tr><td><a href="/hoa-baby-da-lat/">Baby</a></td><td>Rất tốt</td><td>Làm nền, tạo độ bồng</td><td>Lâu, khô dần vẫn đẹp</td><td>Có mùi hơi nồng với một số người; người dễ dị ứng để xa mặt</td></tr>
<tr><td><a href="/hoa-dong-tien-da-lat/">Đồng tiền</a></td><td>Trung bình</td><td>Màu tươi, vui mắt</td><td>Vài ngày đến một tuần</td><td>Rất dễ gục cổ khi thiếu nước; nên có ống nước ở gốc</td></tr>
<tr><td><a href="/hoa-cam-chuong-da-lat/">Cẩm chướng</a></td><td>Tốt</td><td>Nhiều màu, bông nhỏ dễ phối</td><td>Thuộc nhóm bền, thường hơn một tuần</td><td>Tránh để gần trái cây chín (khí ethylene)</td></tr>
<tr><td><a href="/hoa-salem-da-lat/">Salem</a>, <a href="/hoa-bat-tu-da-lat/">bất tử</a></td><td>Rất tốt</td><td>Màu tím, vàng bền</td><td>Khoảng 10–14 ngày, rồi khô tự nhiên</td><td>Ít "tươi" khi lên ảnh cận; hợp làm hoa phụ</td></tr>
<tr><td><a href="/cuc-hoa-mi-da-lat/">Cúc họa mi</a></td><td>Khá</td><td>Trong trẻo, hợp ảnh mùa đông</td><td>Khoảng một tuần</td><td>Chỉ có theo mùa (cuối năm); cánh nhỏ dễ rụng khi chuyền tay nhiều</td></tr>
<tr><td><a href="/hoa-lily-da-lat/">Lily (ly)</a></td><td>Khá</td><td>Sang, bông to</td><td>Lâu nếu còn nụ</td><td><strong>Phấn vàng cam rất dễ dính áo</strong>; nên ngắt nhị trước khi tặng</td></tr>
</table>
<p><strong>Gợi ý chọn nhanh:</strong> nếu chỉ chọn một loài làm chủ đạo, <strong>hướng dương</strong> là lựa chọn phổ biến cho tốt nghiệp vì màu vàng rất nổi trên nền áo tối và nền trời; <strong>hồng</strong> hợp với bó tặng của người yêu, người thân; <strong>cát tường, cẩm chướng, baby</strong> là bộ đôi an toàn khi muốn bó bền, nhẹ, giá vừa. Trộn một hai loài chịu khát tốt (baby, salem, cẩm chướng) vào bó hướng dương hay đồng tiền giúp bó vẫn đầy đặn khi hoa chính bắt đầu mệt.</p>
<p>Đại học Oklahoma State xếp hồng, cẩm chướng, baby, lily, phi yến, mõm sói vào nhóm hoa nhạy với khí ethylene (khí do trái cây chín và hoa tàn thải ra). Bởi vậy đừng để bó hoa chung túi với giỏ trái cây, bánh trái khi mang tới trường.</p>'''),
        ('chon-mau', 'Chọn màu hoa cho ảnh tốt nghiệp', '''
<p>Ảnh tốt nghiệp thường có nền áo choàng tối màu, mũ, tường trường học, cây xanh hoặc bầu trời. Một vài nguyên tắc giúp bó hoa nổi trên ảnh:</p>
<ul>
<li><strong>Màu sáng, ấm nổi trên áo tối:</strong> vàng (hướng dương, hồng vàng), cam, hồng đào, trắng kem. Bó tím đậm, đỏ đậm sát áo đen dễ "chìm" khi chụp ngược sáng.</li>
<li><strong>Tránh trùng màu nền:</strong> nếu áo hoặc dải mũ có màu riêng của khoa, chọn màu hoa tương phản hoặc cùng tông nhưng nhạt hơn, để hoa không lẫn vào áo.</li>
<li><strong>Bó một tông dễ lên ảnh hơn bó nhiều màu.</strong> Năm bảy màu trộn lẫn trông rối khi người nhận ôm nhiều bó. Chọn 1 màu chính, 1 màu phụ và nền trắng (baby) hoặc xanh lá.</li>
<li><strong>Giấy gói trung tính:</strong> kraft nâu, trắng, xám nhạt, kem; giấy kim tuyến, giấy bóng phản sáng dễ làm lóa ảnh dưới nắng.</li>
<li><strong>Nhiều người cùng tặng:</strong> nếu nhóm bạn góp tặng, thống nhất một tông màu cho cả nhóm sẽ cho ảnh tập thể rất đẹp.</li>
</ul>
<table>
<tr><th>Tông màu</th><th>Gợi ý hoa Đà Lạt</th><th>Cảm giác, hợp với ai</th></tr>
<tr><td>Vàng – trắng</td><td>Hướng dương + baby, cúc họa mi</td><td>Tươi sáng, "rực rỡ tương lai"; hợp bạn bè, em, con</td></tr>
<tr><td>Hồng đào – kem</td><td>Hồng đào, cát tường trắng, cẩm chướng hồng</td><td>Dịu dàng; hợp tặng bạn gái, chị, con gái</td></tr>
<tr><td>Trắng – xanh lá</td><td>Hồng trắng, cát tường xanh, lá bạc</td><td>Thanh lịch, trung tính; hợp đồng nghiệp, thầy cô tặng học trò</td></tr>
<tr><td>Tím – trắng</td><td>Cát tường tím, salem, baby</td><td>Nhẹ nhàng, chung thủy; hợp người yêu, bạn thân</td></tr>
<tr><td>Cam – vàng</td><td>Đồng tiền cam, hồng vàng, hướng dương mini</td><td>Năng động; hợp bó nhỏ của bạn bè</td></tr>
</table>
<p>Về ý nghĩa từng màu và những màu nên cẩn trọng khi tặng, xem thêm bài <a href="/y-nghia-mau-hoa/">ý nghĩa màu hoa khi tặng</a>. Với dịp tốt nghiệp, ý nghĩa thường được hiểu thoáng; điều quan trọng là màu hợp với người nhận và đẹp trên ảnh.</p>'''),
        ('co-bo', 'Chọn cỡ bó và kiểu bó theo người tặng', '''
<p>Người nhận sẽ phải cầm bó hoa nhiều giờ, thường kèm theo bằng, túi, quà khác. Một nguyên tắc dễ nhớ: <strong>người tặng càng thân, bó càng được giữ lâu, nhưng không cần to nhất</strong>. Bó vừa phải, cầm một tay được, sẽ xuất hiện trong nhiều ảnh hơn.</p>
<table>
<tr><th>Người tặng</th><th>Kiểu bó gợi ý</th><th>Quy cách tham khảo</th><th>Ghi chú</th></tr>
<tr><td>Bố mẹ, gia đình</td><td>Bó tròn cầm tay, hoa chủ đạo + hoa phụ</td><td>Khoảng 10–20 cành hoa chính</td><td>Bó "ảnh chính" của ngày; có thể đặt hoa có ống nước giữ gốc</td></tr>
<tr><td>Người yêu</td><td>Bó hồng hoặc hướng dương phối baby</td><td>Vừa phải, gọn tay</td><td>Tránh bó quá to khiến người nhận khó cầm cùng bằng tốt nghiệp</td></tr>
<tr><td>Bạn bè thân</td><td>Bó nhỏ, một tông màu</td><td>3–7 cành chính</td><td>Nhóm bạn có thể góp chung một bó đẹp thay vì nhiều bó nhỏ</td></tr>
<tr><td>Bạn học, đồng nghiệp</td><td>Bó mini, một cành gói đẹp</td><td>1–3 cành</td><td>Nhẹ, gọn; một cành hướng dương hoặc hồng gói kraft là đủ trang trọng</td></tr>
<tr><td>Thầy cô tặng học trò</td><td>Bó nhỏ tông trắng – xanh, vàng – trắng</td><td>Nhỏ gọn</td><td>Thường tặng chung cho cả lớp, nên chọn loài bền</td></tr>
</table>
<p><strong>Các kiểu bó hay gặp:</strong></p>
<ul>
<li><strong>Bó tròn cầm tay:</strong> hoa xếp vòng quanh, cuống ngắn, dễ cầm, lên ảnh đẹp nhất.</li>
<li><strong>Bó dài (bó kiểu ôm):</strong> cành dài, hợp hoa lay ơn, lily, hướng dương; đẹp nhưng cồng kềnh khi chụp nhiều.</li>
<li><strong>Một cành gói lẻ:</strong> tiết kiệm, nhẹ, rất hợp khi nhiều người cùng tặng.</li>
<li><strong>Giỏ, hộp hoa:</strong> có mút cắm hoa giữ nước nên bền hơn bó, nhưng nặng và khó cầm chụp ảnh; hợp gửi tặng tại nhà sau buổi lễ hơn là mang tới trường.</li>
</ul>
<p>Nếu định tặng hoa sáp, hoa giấy hay hoa khô thay vì hoa tươi, chúng không sợ héo nhưng thiếu độ tươi khi chụp cận. Một cách dung hòa là bó hoa tươi nhỏ phối thêm vài cành <a href="/hoa-bat-tu-da-lat/">bất tử</a> hoặc salem: sau buổi lễ, phần hoa khô còn giữ lại được làm kỷ niệm.</p>'''),
        ('chon-hoa-tuoi', 'Cách chọn hoa tươi khi mua hoặc nhận bó', '''
<p>Hoa tốt nghiệp nên mua sát ngày nhưng phải tươi thật, vì chỉ cần bó đã "mệt" từ trước là sẽ rũ trước giờ chụp. Khi mua lẻ hoặc nhận bó đặt sẵn, kiểm tra:</p>
<ul>
<li><strong>Hướng dương:</strong> cánh vừa bung, còn hơi cụp vào tâm; tâm chắc, không rụng phấn nhiều; lá xanh, không rũ. Tài liệu của UMass ghi nhận lá hướng dương có thể héo không hồi phục nếu bị để khô khoảng một ngày, nên lá rũ là dấu hiệu hoa đã bị bỏ khô lâu.</li>
<li><strong>Hồng:</strong> bông hé nở chứ chưa bung, <strong>cổ bông cứng</strong> (bóp nhẹ ngay dưới bông thấy chắc). Đại học Illinois lưu ý: bông tươi đứng thẳng; phần cuống ngay dưới bông đã mềm thì bông sẽ ngả gục.</li>
<li><strong>Đồng tiền:</strong> tâm bông chỉ mới mở 1–2 vòng nhị; cuống thẳng, chắc.</li>
<li><strong>Cát tường, cẩm chướng:</strong> có vài bông nở và nhiều nụ; cánh không trong, không thâm mép.</li>
<li><strong>Baby:</strong> bông trắng sáng, không ngả vàng nâu, không mùi chua ở gốc.</li>
<li><strong>Gốc cành:</strong> sạch, không nhớt, không thâm đen. Gốc nhớt là dấu hiệu hoa ngâm nước bẩn lâu ngày.</li>
</ul>
<p>Với bó đặt ở tiệm, hãy hỏi trước tiệm có <strong>bọc giữ nước ở gốc</strong> (bông gòn ướt, túi nước, ống nước) không, và hẹn giờ nhận càng sát giờ lễ càng tốt. Xem thêm các dấu hiệu chung trong bài <a href="/cach-chon-hoa-tuoi-lau/">cách chọn hoa tươi và chăm hoa lâu tàn</a>.</p>'''),
        ('giu-hoa', 'Giữ hoa tươi suốt buổi lễ và buổi chụp ảnh', '''
<p>Đây là phần quyết định bó hoa còn đẹp lúc 3–4 giờ chiều hay không. Mẹo dưới đây dựa trên nguyên tắc chăm hoa cắt cành của các tài liệu khuyến nông: <strong>hoa phải được ngậm no nước trước, giữ mát, và giảm mất nước</strong>.</p>
<h3>Từ tối hôm trước (nếu tự mua hoa về bó)</h3>
<ol>
<li><strong>Cắt gốc dưới nước:</strong> cắt khoảng 2–3 cm gốc khi cành ngập trong chậu nước, để bọt khí không lọt vào cuống làm tắc đường hút nước (UMass, Illinois).</li>
<li><strong>Ngâm nước ấm:</strong> UMass khuyên dùng nước sạch ấm cỡ nước tắm, để nguội dần; Oklahoma State ghi nhận nước ấm giúp cành hút nước nhanh hơn. Ngâm qua đêm ở chỗ mát, tối.</li>
<li><strong>Tước lá dưới:</strong> bỏ hết lá ngập nước, và tước bớt lá trên cành hướng dương, hồng: lá là nơi thoát hơi nước nhiều.</li>
<li><strong>Dùng gói dưỡng hoa</strong> nếu có, pha đúng tỷ lệ ghi trên gói (Illinois). Không có thì để nước thật sạch.</li>
<li><strong>Để nơi mát nhất nhà,</strong> tránh nắng, bếp, quạt thổi thẳng và trái cây chín.</li>
</ol>
<h3>Sáng ngày lễ</h3>
<ul>
<li>Bó hoa càng sát giờ đi càng tốt; cắt lại gốc một lần trước khi bó.</li>
<li><strong>Giữ nước ở gốc:</strong> quấn bông gòn hoặc khăn giấy thấm ướt quanh gốc, bọc ngoài bằng màng bọc thực phẩm hoặc túi nilon buộc chặt, rồi mới gói giấy. Đây là cách các tiệm hoa thường làm cho bó phải để ngoài nước lâu. Với đồng tiền, có thể dùng ống nước cắm hoa từng cành.</li>
<li><strong>Không để hoa trong xe đỗ ngoài nắng</strong>, kể cả vài phút (Mississippi State). Trên xe máy, để bó trong túi giấy lớn, đầu hoa hướng ra sau, tránh gió thổi thẳng.</li>
</ul>
<h3>Tại trường</h3>
<ul>
<li>Lúc chờ, để bó trong bóng râm, dựng đứng, không đặt nằm dưới nắng trên ghế đá hay nắp cốp xe.</li>
<li>Nếu bó có túi nước ở gốc, giữ bó thẳng đứng để nước không chảy ra làm ướt áo.</li>
<li>Mang theo một chai nước nhỏ: giữa buổi có thể nhỏ thêm vào bông gòn ở gốc.</li>
<li>Khi chuyền tay chụp ảnh, cầm ở phần thân bó, không bóp vào bông.</li>
<li>Nhận quá nhiều bó? Nhờ người nhà giữ hộ, để chung trong một thùng hoặc xô có chút nước ở nơi râm mát; lúc chụp chỉ cầm một hai bó.</li>
</ul>
<p>Mississippi State có lời khuyên cho hoa dùng ở sự kiện mà rất hợp với buổi lễ tốt nghiệp: giữ hoa trong nước dưỡng đến lúc cần, cất ở phòng có máy lạnh nếu có, và <strong>hạn chế phơi nắng trực tiếp khi ra ngoài</strong>.</p>'''),
        ('lich', 'Mốc thời gian chuẩn bị hoa tốt nghiệp', '''
<table>
<tr><th>Thời điểm</th><th>Việc cần làm</th></tr>
<tr><td>1–2 tuần trước</td><td>Hỏi người nhận ngày, giờ, địa điểm lễ và màu áo; nếu đặt tiệm, đặt sớm vì mùa tốt nghiệp các tiệm gần trường rất đông đơn; hỏi rõ loài hoa, số cành, cách giữ nước ở gốc, giờ giao</td></tr>
<tr><td>2–3 ngày trước</td><td>Chốt màu, kiểu bó; nếu tự bó, chuẩn bị giấy gói, dây, bông gòn, màng bọc, kéo sắc</td></tr>
<tr><td>Chiều tối hôm trước</td><td>Mua hoa (nếu tự bó), cắt gốc dưới nước, ngâm qua đêm nơi mát</td></tr>
<tr><td>Sáng ngày lễ</td><td>Cắt lại gốc, bó hoa, quấn bông gòn ướt ở gốc; nhận bó đặt tiệm càng sát giờ đi càng tốt</td></tr>
<tr><td>Trong buổi lễ</td><td>Để bó ở bóng râm, dựng đứng; bổ sung nước cho bông gòn giữa buổi</td></tr>
<tr><td>Về đến nhà</td><td>Tháo giấy, cắt gốc dưới nước, cắm bình ngay</td></tr>
</table>
<p>Nếu ở xa Đà Lạt và muốn đặt hoa từ vườn, xem bài <a href="/gui-hoa-da-lat-di-xa/">gửi và vận chuyển hoa Đà Lạt đi xa</a>: hoa gửi xe cần thêm thời gian ngậm nước sau khi nhận, nên phải nhận trước ít nhất một ngày.</p>'''),
        ('sau-le', 'Sau buổi lễ: cứu hoa héo, cắm bình và giữ làm kỷ niệm', '''
<h3>Cứu hoa bị rũ</h3>
<p>Theo UMass, hoa héo thường hồi lại sau 1–2 giờ nếu được cắt lại gốc dưới nước rồi cắm vào nước sạch, bình sạch, để ngâm từ một giờ trở lên; riêng hồng và cúc khó hồi hơn. Cách làm:</p>
<ol>
<li>Tháo hết giấy gói, dây buộc, bông gòn; tách từng cành.</li>
<li>Cắt gốc chéo khoảng 2–3 cm dưới nước.</li>
<li>Cắm vào xô nước ấm ở chỗ mát, tối trong vài giờ, rồi mới cắm vào bình trưng.</li>
<li>Hồng gục cổ: có thể quấn cả cành, bông trong giấy báo cho thẳng rồi ngâm nước; xem chi tiết trong bài <a href="/hoa-hong-da-lat/">hoa hồng Đà Lạt</a>. Đồng tiền gục cổ: cắm nước nông, xem bài <a href="/hoa-dong-tien-da-lat/">hoa đồng tiền</a>.</li>
</ol>
<h3>Cắm bình cho bền</h3>
<ul>
<li>Rửa bình bằng nước ấm và xà phòng trước khi dùng (Illinois, Mississippi State).</li>
<li>Bỏ lá dưới mực nước; dùng gói dưỡng hoa đúng liều.</li>
<li>Cứ 2–3 ngày rửa bình, thay nước mới và cắt lại gốc (Mississippi State); không có dưỡng hoa thì thay nước hằng ngày (Illinois).</li>
<li>Bỏ bông tàn sớm để không ảnh hưởng bông khác; để bình xa nắng, quạt, bếp và đĩa trái cây.</li>
<li>Nhiều bó cùng lúc: gom theo loài hoặc theo màu vào vài bình, hoặc cắm chung một bình thấp để bàn. Xem bài <a href="/cach-cam-hoa-binh-thap/">cách cắm hoa bình thấp</a>.</li>
</ul>
<h3>Giữ làm kỷ niệm</h3>
<p>Muốn giữ lại bó hoa tốt nghiệp, hãy làm khô <strong>khi hoa còn tươi nhất</strong>, sau một hai ngày cắm bình, đừng đợi hoa tàn. Baby, salem, bất tử treo ngược rất dễ; hồng nên vùi hạt hút ẩm để giữ dáng; vài cánh hoa có thể ép vào khung cùng ảnh tốt nghiệp. Hướng dẫn chi tiết trong bài <a href="/cach-lam-hoa-kho-tai-nha/">cách làm hoa khô tại nhà</a>.</p>'''),
        ('loi', 'Lỗi hay gặp và lưu ý khi tặng hoa tốt nghiệp', '''
<table>
<tr><th>Lỗi</th><th>Hậu quả</th><th>Cách tránh</th></tr>
<tr><td>Mua hoa từ hôm trước, để nguyên giấy gói, không cho vào nước</td><td>Hoa rũ ngay đầu buổi lễ</td><td>Ngâm nước qua đêm, sáng mới bó; hoặc nhận bó sát giờ</td></tr>
<tr><td>Để bó trong ô tô, cốp xe, ghế đá dưới nắng</td><td>Cánh cháy mép, lá héo không hồi</td><td>Để bóng râm, dựng đứng; không để trong xe nóng</td></tr>
<tr><td>Tặng lily còn nguyên nhị</td><td>Phấn vàng cam dính áo, khó giặt sạch</td><td>Ngắt nhị khi bông vừa nở, trước khi tặng</td></tr>
<tr><td>Bó quá to, quá nặng</td><td>Người nhận không cầm được lâu, ít lên ảnh</td><td>Chọn bó vừa tay; muốn hoành tráng thì gửi giỏ hoa về nhà</td></tr>
<tr><td>Hoa nhuộm màu, phun kim tuyến</td><td>Thường kém bền hơn; màu nhuộm, kim tuyến có thể dính tay, dính áo trắng khi hoa ướt</td><td>Ưu tiên màu tự nhiên; nếu chọn hoa nhuộm, giữ khô phần bông</td></tr>
<tr><td>Ghim, kẽm lộ đầu nhọn trong bó</td><td>Đâm tay, móc rách áo choàng</td><td>Kiểm tra bó, bẻ gập hoặc quấn băng keo đầu kẽm</td></tr>
<tr><td>Túi nước ở gốc buộc lỏng</td><td>Nước chảy ướt áo, ướt bằng</td><td>Buộc chặt, bọc hai lớp; luôn giữ bó thẳng đứng</td></tr>
<tr><td>Để bó chung với trái cây, bánh</td><td>Hoa nhạy ethylene (hồng, cẩm chướng, baby) nhanh tàn</td><td>Để riêng, thoáng</td></tr>
</table>
<p><strong>Lưu ý an toàn:</strong></p>
<ul>
<li><strong>Thú cưng:</strong> nhà người nhận có mèo thì không nên tặng lily. Theo ASPCA (Mỹ), mọi bộ phận của cây lily, kể cả phấn và nước cắm, đều có thể gây tổn thương thận nặng cho mèo. Baby (Gypsophila) có thể gây khó chịu tiêu hóa nhẹ ở chó mèo nếu ăn phải. Hướng dương và đồng tiền không nằm trong danh sách cây độc với chó mèo của ASPCA.</li>
<li><strong>Người dễ dị ứng phấn hoa:</strong> chọn hồng, cát tường, cẩm chướng hoặc hướng dương ít phấn; tránh bó có nhiều bông nở bung, rụng phấn.</li>
<li><strong>Hoa giả, hoa sáp</strong> không có rủi ro trên nhưng nên chọn loại không có mùi hóa chất nồng khi người nhận cầm sát mặt chụp ảnh.</li>
</ul>'''),
    ],
    faq=[
        ('Tốt nghiệp nên tặng hoa gì?', 'Hướng dương là lựa chọn phổ biến vì màu vàng rất nổi trên ảnh và mang cảm giác tươi sáng. Hồng hợp bó tặng của người yêu, gia đình; cát tường, cẩm chướng, baby nhẹ, bền và dễ phối. Nên chọn loài chịu được việc thiếu nước vài giờ.'),
        ('Làm sao để bó hoa tốt nghiệp không bị héo khi chụp ảnh?', 'Ngâm hoa no nước từ tối hôm trước (cắt gốc dưới nước, nước ấm, để chỗ mát), sáng mới bó và quấn bông gòn ướt bọc nilon ở gốc. Tại trường để bó trong bóng râm, dựng đứng, không để trong xe nóng; giữa buổi nhỏ thêm nước vào bông gòn.'),
        ('Bó hoa tốt nghiệp nên to cỡ nào?', 'Vừa tay người nhận là đẹp nhất, vì họ phải cầm cùng bằng, túi và nhiều bó khác suốt buổi. Bố mẹ có thể chọn bó khoảng 10–20 cành hoa chính; bạn bè, đồng nghiệp tặng bó mini hoặc một cành gói đẹp là đủ.'),
        ('Màu hoa nào lên ảnh tốt nghiệp đẹp?', 'Màu sáng và ấm như vàng, cam, hồng đào, trắng kem nổi rõ trên nền áo choàng tối. Bó một tông màu chính kèm nền trắng hoặc xanh lá dễ lên ảnh hơn bó nhiều màu; giấy gói nên trung tính, tránh giấy bóng gây lóa.'),
        ('Có nên tặng hoa lily dịp tốt nghiệp không?', 'Được, nhưng nên ngắt nhị trước khi tặng vì phấn lily rất dễ dính áo. Nếu nhà người nhận có mèo thì nên chọn hoa khác, vì theo ASPCA lily rất độc với mèo.'),
        ('Hoa tốt nghiệp héo rồi có cứu được không?', 'Thường được nếu chưa héo quá lâu: tháo giấy gói, cắt gốc dưới nước rồi ngâm trong nước sạch ở chỗ mát từ một giờ trở lên; nhiều loài hồi lại sau 1–2 giờ. Hồng và cúc khó hồi hơn.'),
    ],
    sources=[
        ('Tuổi Trẻ – Chuyện về hàng ngàn bó hoa dưới tượng đài Đại học Bách khoa Hà Nội (29/9/2026)', 'https://tuoitre.vn/chuyen-ve-hang-ngan-bo-hoa-duoi-tuong-dai-dai-hoc-bach-khoa-ha-noi-100260928224827189.htm'),
        ('Mississippi State University Extension – Mississippi Grown Cut Flowers Care Guide', 'https://extension.msstate.edu/publications/mississippi-grown-cut-flowers-care-guide'),
        ('UMass Extension – Care for Cut Flowers', 'https://www.umass.edu/agriculture-food-environment/home-lawn-garden/fact-sheets/care-for-cut-flowers'),
        ('UMass Extension – Postharvest Handling of Six Field-Grown Cut Flowers', 'https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/postharvest-handling-of-six-field-grown-cut-flowers-astilbe-gladiolus-helianthus-liatris'),
        ('University of Illinois Extension – Bright blooms: how to care for flower bouquets (2/2026)', 'https://extension.illinois.edu/blogs/good-growing/2026-02-13-bright-blooms-how-care-flower-bouquets'),
        ('University of Illinois Extension – Valentine flower care', 'https://extension.illinois.edu/blogs/ilriverhort/2014-02-14-valentine-flower-care-james-schuster'),
        ('Oklahoma State University Extension – The Care and Handling of Cut Flowers', 'https://extension.okstate.edu/fact-sheets/the-care-and-handling-of-cut-flowers.html'),
        ('ASPCA – Toxic and Non-Toxic Plants', 'https://www.aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants'),
    ],
    related=[('Hoa hướng dương', '/hoa-huong-duong-da-lat/'), ('Ý nghĩa màu hoa', '/y-nghia-mau-hoa/'),
             ('Hoa sinh nhật tặng gì', '/hoa-sinh-nhat-tang-gi/'), ('Cách làm hoa khô', '/cach-lam-hoa-kho-tai-nha/'),
             ('Chọn hoa tươi lâu tàn', '/cach-chon-hoa-tuoi-lau/')],
)
