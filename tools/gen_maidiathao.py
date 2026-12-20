from article import build_article
A = dict(
    slug='mai-dia-thao-chau-tet',
    date='2026-12-20',
    title='Mai địa thảo chậu chưng Tết: cách chọn chậu đẹp, chăm bền',
    desc='Mai địa thảo chưng Tết: phân biệt dòng lá nhỏ và New Guinea, chọn chậu nhiều nụ, đặt chỗ nào, tưới ra sao, xử lý rũ, rụng nụ, bệnh sương mai, giữ cây sau Tết.',
    h1='Mai địa thảo chậu chưng Tết: cách chọn chậu đẹp, chăm hoa bền và giữ cây sau Tết',
    lede='Mai địa thảo là chậu hoa nhỏ, phủ kín bông đỏ, hồng, cam, tím, trắng – giá mềm, hợp bậu cửa sổ, ban công, chậu treo hiên nhà ngày Tết. Cây dễ trồng nhưng có một “tính khí” riêng: <strong>thiếu nước là rũ ngay, thừa nước là thối gốc</strong>, và rất sợ lạnh. Bài này giúp bạn phân biệt hai dòng mai địa thảo hay gặp ở chợ hoa, chọn chậu đúng độ nụ, chăm để hoa đẹp suốt mấy ngày Tết và giữ cây ra hoa tiếp sau Tết.',
    sections=[
        ('mai-dia-thao-la-gi', 'Mai địa thảo là cây gì? Không phải mai vàng', '''
<p>Dù mang chữ “mai”, mai địa thảo <strong>không có họ hàng gì với mai vàng</strong>. Đây là cây thân thảo thuộc chi <em>Impatiens</em>, họ Bóng nước (Balsaminaceae) – cùng họ với cây bóng nước (móng tay) quen thuộc ở quê. Thân cây mọng nước, giòn; lá có răng cưa; hoa 5 cánh xòe phẳng, có giống cánh kép trông như hoa hồng nhỏ. Cái tên “địa thảo” (cỏ sát đất) gợi đúng dáng cây: thấp, mọc thành bụi tròn, nở hoa phủ kín mặt chậu.</p>
<p>Các trang hướng dẫn trồng cây trong nước thường ghi tên khoa học của mai địa thảo là <em>Impatiens walleriana</em>, nguồn gốc Đông Phi (báo Dân tộc & Miền núi, TTXVN). Đây cũng là loài mà sách vườn tược tiếng Anh gọi là <em>busy Lizzie</em> hay <em>impatiens</em>. Cái tên chi <em>Impatiens</em> nghĩa là “nóng vội”, vì quả chín chỉ cần chạm nhẹ là nứt bung, bắn hạt ra xa (Đại học bang North Carolina).</p>
<p>Ngoài chợ, tên “mai địa thảo” còn được người bán dùng cho cả nhóm <strong>New Guinea</strong> (<em>Impatiens hawkeri</em> và các giống lai) – lá to, bóng, có khi viền đỏ hoặc vằn vàng, bông to hơn. Hai nhóm chăm gần giống nhau nhưng khác ở chỗ chịu nắng và chịu bệnh, nên đáng phân biệt trước khi mua (xem bảng bên dưới).</p>
<p>Mai địa thảo là hoa chậu Tết phổ biến ở nhiều làng hoa. Ví dụ vụ Tết Đinh Mùi 2027, các nhà vườn ở làng hoa truyền thống An Lạc (phường Đông Hà, Quảng Trị) trồng mai địa thảo cùng cúc mâm xôi, dạ yến thảo và các loại hoa treo, hoa để bàn, xuống giống từ khoảng rằm tháng Sáu âm lịch (Báo Tin Tức – TTXVN, 12/2026). Ở Đà Lạt, mai địa thảo bán lẫn trong các hàng hoa chậu mini, hoa treo cùng păng-xê, cúc chậu.</p>'''),
        ('hai-dong', 'Hai dòng mai địa thảo hay gặp: so sánh nhanh', '''
<table>
<tr><th>Đặc điểm</th><th>Mai địa thảo lá nhỏ (<em>I. walleriana</em>)</th><th>Dòng New Guinea (<em>I. hawkeri</em> và giống lai)</th></tr>
<tr><td>Lá</td><td>Nhỏ, mỏng, xanh tươi</td><td>To, dày, bóng; nhiều giống viền đỏ hoặc có vằn</td></tr>
<tr><td>Bông</td><td>Nhỏ, rất nhiều; có giống cánh đơn và cánh kép</td><td>To hơn, màu đậm, nổi bật</td></tr>
<tr><td>Ánh sáng</td><td>Ưa bóng râm hoặc nắng nhẹ buổi sáng; nắng gắt dễ cháy lá</td><td>Chịu sáng tốt hơn, hợp nắng sáng – râm chiều</td></tr>
<tr><td>Bệnh sương mai (downy mildew)</td><td>Rất dễ nhiễm, cây có thể rụi nhanh</td><td>Kháng bệnh cao</td></tr>
<tr><td>Hợp đặt ở đâu dịp Tết</td><td>Hiên có mái, cửa sổ sáng, chậu treo hành lang</td><td>Ban công, bậc thềm có nắng sáng</td></tr>
</table>
<p>Phần ánh sáng tổng hợp theo Khuyến nông Đại học Minnesota (dòng walleriana cần bóng râm, dòng New Guinea chịu nắng hơn) và Khuyến nông Đại học bang Iowa (New Guinea đẹp nhất ở chỗ có nắng sáng, râm chiều). Phần bệnh theo Đại học Massachusetts: <em>I. walleriana</em> đặc biệt dễ nhiễm sương mai, còn New Guinea kháng bệnh cao.</p>
<p><strong>Mẹo chọn nhanh:</strong> nhà bạn nắng nhiều (ban công hướng Đông, sân trước) – chọn dòng lá to New Guinea; nhà ít nắng, muốn treo hiên hay đặt cửa sổ – dòng lá nhỏ cho bông dày, rực hơn.</p>'''),
        ('chon-chau', 'Cách chọn chậu mai địa thảo đẹp', '''
<h3>1. Chọn chậu còn nhiều nụ</h3>
<p>Mai địa thảo không nở đồng loạt một lần rồi thôi như cúc mâm xôi: cây <strong>ra hoa liên tục</strong>, bông này tàn có bông khác thay. Vì vậy chậu đẹp là chậu vừa có hoa đang nở, vừa có <strong>nhiều nụ nhỏ</strong> ở nách lá phía trên. Lật nhẹ vài cành xem: nụ xanh căng, đều – cây còn sức nở dài ngày. Chậu chỉ toàn hoa nở, không thấy nụ, thường là cây đã “già” hoặc thiếu chăm, chưng vài hôm là thưa bông.</p>
<h3>2. Nhìn dáng bụi và thân</h3>
<ul>
<li>Bụi <strong>tròn, thấp, đều</strong>, hoa phủ đều mặt chậu; tránh cây vươn cao, cành dài lộ thân trơ – dấu hiệu cây bị để chỗ thiếu sáng.</li>
<li>Thân mọng, cứng, không bị nhũn hay thâm đen ở gốc. Thân mai địa thảo giòn, cành gãy rất dễ – nhìn xem có cành dập, gãy không.</li>
</ul>
<h3>3. Lật mặt dưới lá</h3>
<p>Đây là bước nhiều người bỏ qua. Mặt dưới lá phải sạch: không có lớp <strong>mốc trắng như bông</strong> (dấu hiệu bệnh sương mai), không có chấm nhỏ li ti, tơ nhện mảnh (nhện đỏ), không có rệp. Lá phía trên không vàng loang lổ, mép lá không quăn xuống. Theo Đại học Florida (UF/IFAS), bệnh sương mai lúc đầu chỉ làm lá hơi vàng, lốm đốm, rất giống thiếu dinh dưỡng – nên gặp chậu lá vàng lạ, mép cong xuống thì tốt nhất đừng mua, nhất là khi định đặt cạnh các chậu khác.</p>
<h3>4. Kiểm tra chậu và đất</h3>
<ul>
<li>Chậu phải có <strong>lỗ thoát nước</strong>; chậu treo cũng vậy. Khuyến nông Đại học Minnesota nhấn mạnh mọi chậu, giỏ treo trồng mai địa thảo đều cần lỗ thoát nước.</li>
<li>Nhấc thử: đất ẩm vừa, không sũng nước, không mùi chua. Chậu nhẹ bất thường, đất khô trắng là cây vừa bị thiếu nước – cây vẫn có thể hồi nhưng thường rụng bớt nụ.</li>
</ul>
<h3>5. Chọn màu và quy cách theo chỗ đặt</h3>
<ul>
<li><strong>Chậu treo / giỏ treo:</strong> hợp hiên nhà, hành lang, cửa sổ; nên chọn dòng lá nhỏ, bông dày, rủ đẹp.</li>
<li><strong>Chậu để bàn, chậu nhỏ:</strong> đặt bàn khách, kệ cửa sổ; chọn màu hợp bộ hoa Tết trong nhà (đỏ, cam, hồng tươi hợp không khí Tết; trắng, hồng phấn hợp phòng làm việc).</li>
<li><strong>Khay, chậu dài:</strong> xếp dọc bậu cửa, lối đi; mua nhiều chậu cùng màu cho đều.</li>
<li>Mua nhiều chậu: đặt cạnh nhau so <strong>cỡ bụi, màu, độ dày bông</strong> trước khi trả tiền.</li>
</ul>'''),
        ('van-chuyen', 'Chở mai địa thảo về nhà không gãy, không rũ', '''
<ul>
<li>Cành giòn và mọng nước nên <strong>dễ gãy khi bị ép</strong>: xếp chậu đứng thẳng trong thùng, chèn giấy giữa các chậu, không chồng chậu lên nhau.</li>
<li>Chậu treo: tháo móc treo hoặc cột gọn dây để chậu không đung đưa va đập; cầm phía dưới đáy chậu, đừng xách bằng cành.</li>
<li>Không để cây trong cốp xe, thùng xe kín dưới nắng: cây mất nước rất nhanh và rũ rạp.</li>
<li>Về đến nhà, nếu đất khô thì tưới ngay, để cây nghỉ ở chỗ râm mát, thoáng gió nửa ngày rồi mới đưa ra vị trí chưng.</li>
<li>Mua ở Đà Lạt chở xuống vùng nóng (TP.HCM, miền Trung): cây chuyển từ chỗ mát sang chỗ nóng dễ sốc, vài ngày đầu nên đặt chỗ râm, tưới đều, đừng đưa ra nắng gắt ngay.</li>
</ul>'''),
        ('dat-o-dau', 'Đặt mai địa thảo ở đâu ngày Tết', '''
<h3>Ánh sáng</h3>
<ul>
<li><strong>Dòng lá nhỏ:</strong> chỗ sáng nhưng tránh nắng gắt chiếu thẳng – hiên có mái, cửa sổ hướng Đông, gốc cây, ban công có lưới che. Hội Làm vườn Hoàng gia Anh (RHS) cho biết phần lớn mai địa thảo không hợp nắng gắt cả ngày.</li>
<li><strong>Dòng New Guinea:</strong> chịu được nắng sáng; vẫn nên che bớt nắng gắt buổi trưa – chiều.</li>
<li>Chưng trong nhà: đặt chỗ sáng nhất, gần cửa sổ. Chỗ tối quá lâu cây vươn cành, ít nụ, rụng nụ. Sau Tết nên đưa cây ra chỗ sáng hơn.</li>
</ul>
<h3>Nhiệt độ – điểm cần nhớ khi chưng ở Đà Lạt</h3>
<p>Mai địa thảo là cây vùng nhiệt đới, <strong>rất nhạy với lạnh</strong> (Khuyến nông Đại học Minnesota). RHS khuyên nếu muốn giữ cây qua mùa lạnh thì để nơi nhiệt độ không xuống dưới khoảng 10°C. Những đêm cuối năm ở Đà Lạt có thể khá lạnh, nên:</p>
<ul>
<li>Ban ngày treo ngoài hiên đón nắng, <strong>tối mang vào trong nhà</strong> hoặc dưới mái kín gió, nhất là những đêm có gió mùa lạnh.</li>
<li>Không để cây hứng sương đêm, mưa phùn kéo dài: lá ướt lâu kèm lạnh là điều kiện thuận lợi cho bệnh mốc.</li>
<li>Ở miền Nam, miền Trung trời ấm thì không lo lạnh, nhưng phải lo <strong>nắng gắt và gió khô</strong> làm cây mất nước.</li>
</ul>
<h3>Tránh những chỗ này</h3>
<ul>
<li>Gió máy lạnh, quạt thổi thẳng, gió lùa ở cửa ra vào.</li>
<li>Sát bếp, cạnh lư nhang khói đậm nhiều ngày.</li>
<li>Bậu cửa kính hứng nắng chiều – kính hắt nóng làm cháy lá, héo bông.</li>
</ul>'''),
        ('tuoi-nuoc', 'Tưới nước: chìa khóa giữ mai địa thảo tươi', '''
<p>Mai địa thảo <strong>ưa ẩm</strong>, cần tưới thường xuyên, nhưng lượng nước phụ thuộc rất nhiều vào chỗ đặt (Khuyến nông Đại học Minnesota). Cây báo thiếu nước rất rõ: cả bụi rũ rạp như sắp chết. Tin vui là cây <strong>thường hồi lại nhanh</strong> sau khi được tưới; tin xấu là rũ nhiều lần thì cây rụng nụ, lá vàng, mất hẳn vẻ đẹp.</p>
<table>
<tr><th>Chỗ đặt</th><th>Cách kiểm tra và tưới</th></tr>
<tr><td>Chậu treo, chậu nhỏ ngoài hiên có nắng</td><td>Thường phải tưới <strong>mỗi ngày</strong>; ngày nắng gió có thể kiểm tra cả sáng và chiều</td></tr>
<tr><td>Chậu lớn, chậu đất nung trên sân</td><td>Sờ đất mỗi ngày; lớp đất mặt 2–3 cm khô thì tưới đẫm</td></tr>
<tr><td>Chậu chưng trong nhà, Đà Lạt trời lạnh</td><td>Đất lâu khô hơn hẳn: chỉ tưới khi mặt đất se khô, tuyệt đối không để nước đọng đáy</td></tr>
</table>
<p>Khuyến nông Đại học Minnesota khuyên chậu và giỏ treo nên tưới hằng ngày (giỏ treo ít nhất một lần mỗi ngày); với cây trồng đất thì chỉ tưới khi lớp đất mặt khoảng 2,5–5 cm đã khô. Dù tưới nhiều hay ít, nhớ mấy nguyên tắc:</p>
<ul>
<li><strong>Tưới vào gốc</strong>, tưới chậm cho nước thấm đều đến khi chảy ra lỗ đáy chậu.</li>
<li><strong>Không tưới lên hoa và lá</strong>, nhất là buổi chiều tối: RHS cho biết điều kiện ẩm ướt làm nấm mốc phát triển trên hoa, lá khiến cây rũ gục.</li>
<li><strong>Đổ nước đọng</strong> trong đĩa lót sau khi tưới. Rễ ngâm nước lâu sẽ thối (RHS).</li>
<li>Chậu có lớp giấy kiếng, túi nilon bọc trang trí: tháo ra hoặc xé lỗ đáy để nước thoát.</li>
<li>Thấy cây rũ <strong>dù đất còn ướt</strong> – đừng tưới thêm! Đó có thể là dấu hiệu thối rễ hoặc cây bị sốc nóng; xem bảng lỗi bên dưới.</li>
</ul>'''),
        ('bon-phan-tia', 'Bón phân và tỉa cành trong mấy tuần chưng Tết', '''
<ul>
<li><strong>Bón phân:</strong> cây mua về đã được nhà vườn bón đủ để ra hoa, mấy tuần quanh Tết <strong>không cần bón thêm</strong>. Nếu giữ cây lâu dài sau Tết, Khuyến nông Đại học bang Iowa gợi ý cây trồng chậu bón phân hòa tan khoảng 2 tuần một lần; Khuyến nông Đại học Minnesota thì khuyên bón hằng tháng loại phân có lân cao hơn đạm để kích thích ra hoa. Luôn pha nhạt theo hướng dẫn trên bao bì – bón đậm dễ cháy rễ.</li>
<li><strong>Ngắt hoa tàn:</strong> mai địa thảo có khả năng “tự làm sạch” – bông tàn tự rụng, không bắt buộc phải ngắt (Trung tâm Thông tin Làm vườn Đại học Clemson). Tuy vậy, nhặt bỏ cánh rụng trên lá và mặt chậu giúp cây sạch sẽ, hạn chế mốc.</li>
<li><strong>Tỉa ngọn:</strong> cây ít cần tỉa vì tự mọc thành bụi. Khi cành vươn dài, trơ thân, RHS khuyên bấm hoặc cắt ngọn để cây đâm nhánh mới từ phía dưới – nhưng việc này nên để sau Tết, vì bấm ngọn sẽ mất bớt nụ đang có.</li>
</ul>'''),
        ('loi-hay-gap', 'Lỗi hay gặp và cách xử lý', '''
<table>
<tr><th>Hiện tượng</th><th>Nguyên nhân thường gặp</th><th>Cách xử lý</th></tr>
<tr><td>Cả bụi rũ gục, đất khô</td><td>Thiếu nước, nắng gió mạnh</td><td>Tưới đẫm vào gốc, đưa vào chỗ râm; thường vài giờ sau cây đứng lại</td></tr>
<tr><td>Cây rũ dù đất ướt, gốc thâm mềm</td><td>Úng nước, thối rễ – thối gốc</td><td>Đổ nước đọng, tháo lớp bọc, ngưng tưới đến khi đất se; gốc đã nhũn đen thì khó cứu, có thể cắt ngọn khỏe đem giâm</td></tr>
<tr><td>Rụng nụ, rụng hoa hàng loạt</td><td>Thay đổi chỗ đặt đột ngột (nóng – lạnh, sáng – tối), thiếu nước rồi tưới dồn, gió lạnh</td><td>Giữ một chỗ đặt ổn định, tưới đều, tránh gió lùa; cây sẽ ra nụ mới</td></tr>
<tr><td>Cành vươn dài, ít hoa</td><td>Thiếu sáng</td><td>Chuyển ra chỗ sáng hơn; sau Tết tỉa ngọn cho cây đâm nhánh</td></tr>
<tr><td>Lá cháy mép, bông héo nhanh</td><td>Nắng gắt chiếu thẳng, kính hắt nóng (nhất là dòng lá nhỏ)</td><td>Chuyển vào chỗ nắng nhẹ hoặc che bớt nắng trưa – chiều</td></tr>
<tr><td>Lá vàng lốm đốm, mép quăn xuống, mặt dưới có mốc trắng</td><td>Bệnh sương mai (downy mildew) – gặp ở dòng lá nhỏ</td><td>Cách ly ngay khỏi các chậu khác; cây nhiễm không hồi phục được (xem mục dưới)</td></tr>
<tr><td>Chấm nhỏ li ti trên lá, có tơ mảnh</td><td>Nhện đỏ, thường khi khô nóng</td><td>Xịt rửa mặt dưới lá bằng nước sạch, cách ly chậu; hạn chế dùng thuốc trong nhà</td></tr>
</table>
<h3>Nhận biết bệnh sương mai trên mai địa thảo</h3>
<p>Đây là bệnh đáng lo nhất của dòng lá nhỏ. Bệnh do một loại vi sinh vật giống nấm (<em>Plasmopara obducens</em>) gây ra và chỉ hại cây chi <em>Impatiens</em> (Khuyến nông Đại học Maryland). Theo Đại học Massachusetts và UF/IFAS, dấu hiệu thường thấy:</p>
<ul>
<li>Lúc đầu vài lá hơi vàng hoặc lốm đốm, rất giống thiếu phân; có khi mép lá quăn xuống, mặt trên có vệt xám mờ.</li>
<li>Sau đó <strong>mặt dưới lá xuất hiện lớp mốc trắng, mịn như bông</strong> – đây là dấu hiệu chắc chắn nhất.</li>
<li>Lá rồi hoa rụng dần, trơ cành; cây có thể gục rất nhanh.</li>
</ul>
<p>Cơ quan nông nghiệp bang Maine (Mỹ) cho biết cây đã nhiễm <strong>không thể hồi phục</strong>: nên nhổ cả rễ, cho vào túi kín bỏ đi và <strong>không ủ làm phân</strong>. Bệnh phát triển mạnh khi lá ướt lâu, chỗ trồng quá râm, cây chen chúc bí gió – vì vậy tưới gốc và đặt chỗ thoáng là cách phòng tốt nhất. Dòng New Guinea kháng bệnh này cao, là lựa chọn an toàn nếu nhà bạn ẩm, ít gió.</p>'''),
        ('sau-tet', 'Sau Tết: giữ mai địa thảo ra hoa tiếp', '''
<p>Khác với nhiều loại hoa chậu Tết chỉ đẹp một đợt, mai địa thảo có thể <strong>tiếp tục ra hoa nhiều tháng</strong> nếu được chăm đúng. Sau Tết bạn có thể:</p>
<ul>
<li><strong>Chuyển cây về chỗ “ruột”</strong>: nơi sáng, có nắng nhẹ buổi sáng, thoáng gió, tránh nắng gắt chiều.</li>
<li><strong>Tỉa gọn:</strong> cắt bớt cành vươn dài, cành trơ lá; cây sẽ đâm nhánh mới và ra lứa nụ mới sau vài tuần.</li>
<li><strong>Bón nhẹ định kỳ</strong> bằng phân hòa tan pha loãng như hướng dẫn ở trên.</li>
<li><strong>Thay chậu</strong> nếu rễ đã kín chậu, đất mau khô: chọn chậu rộng hơn một chút, đất tơi xốp, thoát nước tốt. Khuyến nông Đại học Minnesota cho biết mai địa thảo ưa đất giàu hữu cơ, độ pH khoảng 6–6,5.</li>
<li><strong>Giâm cành nhân giống:</strong> khi cây già, cành dài xấu, thay vì giữ cây cũ, hãy cắt các ngọn khỏe dài khoảng 8–10 cm, tỉa bớt lá dưới, cắm vào giá thể ẩm, sạch, để chỗ sáng nhẹ. Cành mai địa thảo ra rễ khá dễ; khi rễ đã ổn định mới trồng ra chậu. Đây cũng là cách RHS gợi ý để có cây cho năm sau thay vì mua mới.</li>
</ul>
<p>Lưu ý: cây giâm từ cành chậu đang bị bệnh sương mai sẽ mang bệnh theo – chỉ giâm từ cây khỏe, lá sạch.</p>'''),
        ('luu-y', 'Lưu ý an toàn khi chưng mai địa thảo', '''
<ul>
<li><strong>Thú cưng:</strong> Hiệp hội ASPCA (Mỹ) xếp các loài <em>Impatiens</em> (busy Lizzie, patient plant) vào nhóm <strong>không độc</strong> với chó và mèo. Dù vậy, thú cưng ăn nhiều lá cây bất kỳ cũng có thể bị khó chịu đường tiêu hóa, nên vẫn đặt chậu ngoài tầm gặm.</li>
<li><strong>Quả “nổ”:</strong> quả chín chạm vào là nứt bung bắn hạt – trẻ nhỏ thích thú nhưng nên nhắc bé không bóp quả gần mắt.</li>
<li><strong>Chậu treo:</strong> đất ngậm nước khá nặng; kiểm tra móc treo, dây treo chắc chắn, không treo ngay trên lối đi người già, trẻ nhỏ hay qua lại.</li>
<li>Chậu bệnh sương mai: bỏ cả cây lẫn đất bằng túi kín, rửa chậu trước khi trồng lại; không đặt chậu mới mua cạnh chậu đang bệnh.</li>
</ul>'''),
    ],
    faq=[
        ('Mai địa thảo có phải là mai vàng không?', 'Không. Mai địa thảo là cây thân thảo thấp thuộc chi Impatiens, họ Bóng nước (cùng họ với cây bóng nước), hoa nhiều màu như đỏ, hồng, cam, tím, trắng. Cây chỉ trùng chữ “mai” trong tên gọi, không liên quan đến mai vàng.'),
        ('Mai địa thảo chưng Tết được bao lâu?', 'Mai địa thảo ra hoa liên tục, bông tàn có bông mới thay. Chọn chậu còn nhiều nụ, đặt chỗ sáng và tưới đều thì cây đẹp suốt dịp Tết và có thể ra hoa tiếp nhiều tháng sau Tết.'),
        ('Bao lâu tưới mai địa thảo một lần?', 'Không có lịch cố định. Chậu treo và chậu nhỏ ngoài hiên có nắng thường phải tưới mỗi ngày; chậu trong nhà hoặc ở Đà Lạt trời lạnh thì chỉ tưới khi mặt đất se khô. Luôn tưới vào gốc, không tưới lên hoa lá và đổ nước đọng ở đĩa lót.'),
        ('Mai địa thảo bị rũ phải làm sao?', 'Nếu đất khô, tưới đẫm vào gốc và đưa cây vào chỗ râm, cây thường đứng lại sau vài giờ. Nếu đất vẫn ướt mà cây rũ, gốc thâm mềm thì có thể cây bị úng, thối rễ: ngưng tưới, đổ nước đọng, để đất se lại.'),
        ('Mai địa thảo để trong nhà được không?', 'Được, nhưng nên đặt chỗ sáng nhất, gần cửa sổ, tránh gió máy lạnh và gió lùa. Để chỗ tối lâu cây sẽ vươn cành, ít nụ và rụng nụ; sau Tết nên đưa cây ra nơi có nắng nhẹ buổi sáng.'),
        ('Mai địa thảo có độc với chó mèo không?', 'Theo ASPCA, các loài Impatiens không độc với chó và mèo. Tuy vậy, thú cưng ăn nhiều lá cây bất kỳ vẫn có thể khó chịu đường tiêu hóa, nên đặt chậu ngoài tầm gặm.'),
    ],
    sources=[
        ('Báo Tin Tức (TTXVN) – Làng hoa An Lạc tất bật đón đầu thị trường Tết 2027 (12/2026)', 'https://baotintuc.vn/lang-hoa-an-lac-tat-bat-don-dau-thi-truong-tet-2027-post1409431.html'),
        ('Báo Dân tộc & Miền núi (TTXVN) – Kỹ thuật trồng cây mai địa thảo', 'https://dantocmiennui.baotintuc.vn/ky-thuat-trong-cay-mai-dia-thao-de-ban-cong-ruc-ro-sac-hoa-post170708.html'),
        ('University of Minnesota Extension – Impatiens', 'https://extension.umn.edu/flowers/impatiens'),
        ('Royal Horticultural Society (RHS) – How to grow Impatiens', 'https://www.rhs.org.uk/plants/impatiens/growing-guide'),
        ('Clemson University HGIC – Impatiens', 'https://hgic.clemson.edu/factsheet/impatiens/'),
        ('Iowa State University Extension – Growing Impatiens in the Home Garden', 'https://yardandgarden.extension.iastate.edu/how-to/growing-impatiens-home-garden'),
        ('NC State Extension – Impatiens walleriana', 'https://plants.ces.ncsu.edu/plants/impatiens-walleriana/'),
        ('UMass Amherst – Downy Mildew of Impatiens', 'https://www.umass.edu/agriculture-food-environment/greenhouse-floriculture/fact-sheets/downy-mildew-of-impatiens'),
        ('UF/IFAS Extension – Impatiens Downy Mildew (PP309)', 'https://edis.ifas.ufl.edu/publication/PP309'),
        ('University of Maryland Extension – Downy mildew of impatiens', 'https://extension.umd.edu/resource/downy-mildew-impatiens'),
        ('Maine DACF – Impatiens Downy Mildew', 'https://www.maine.gov/dacf/php/horticulture/idm.shtml'),
        ('ASPCA – Impatience Plant (Impatiens spp.)', 'https://www.aspca.org/node/5016'),
    ],
    related=[('Hoa chậu Đà Lạt', '/hoa-chau-da-lat/'), ('Cúc mâm xôi chưng Tết', '/cuc-mam-xoi-da-lat/'),
             ('Hoa păng-xê Đà Lạt', '/hoa-pang-xe-da-lat/'), ('Hoa Tết Đà Lạt 2027', '/hoa-tet-da-lat-2027/')],
)
