from article import build_article
A = dict(
    slug='hoa-cuoi-da-lat',
    date='2026-12-19',
    title='Hoa cưới bằng hoa Đà Lạt: chọn hoa cầm tay, giữ hoa tươi cả ngày',
    desc='Chọn hoa cưới bằng hoa Đà Lạt: loài hoa hợp bó cầm tay, hoa cài áo, hoa bàn tiệc; tông màu, đặt hoa khi nào và cách giữ hoa cưới tươi suốt buổi lễ.',
    h1='Hoa cưới bằng hoa Đà Lạt: chọn hoa cầm tay, hoa trang trí và giữ hoa tươi suốt ngày cưới',
    lede='Mùa cưới cuối năm cũng là mùa hoa Đà Lạt đẹp và nhiều loại nhất. Hồng, cát tường, baby, mao lương, rum, cẩm tú cầu, lan… đều có thể làm nên một bó hoa cầm tay đẹp – nhưng mỗi loài có “tính nết” riêng: loài chịu nóng giỏi, loài héo rất nhanh nếu rời nước. Bài này giúp cô dâu chú rể và người nhà chọn đúng hoa, đặt hoa đúng lúc và giữ hoa tươi từ lúc rước dâu đến khi tiệc tàn.',
    sections=[
        ('cac-loai-hoa-cuoi', 'Một đám cưới cần những loại hoa nào?', '''
<table>
<tr><th>Hạng mục</th><th>Dùng cho</th><th>Lưu ý chọn hoa</th></tr>
<tr><td>Hoa cầm tay cô dâu</td><td>Lễ gia tiên, lễ đường, chụp ảnh</td><td>Nhẹ tay, bền khi rời nước vài giờ, hợp màu áo</td></tr>
<tr><td>Hoa cài áo chú rể, bố mẹ hai bên</td><td>Cài ngực áo vest/áo dài</td><td>Bông nhỏ, chắc, ít rụng phấn (tránh lily)</td></tr>
<tr><td>Hoa bàn thờ gia tiên</td><td>Lễ ăn hỏi, lễ rước dâu</td><td>Bình cao, bền nhiều ngày; màu đỏ, hồng, vàng</td></tr>
<tr><td>Hoa xe cưới</td><td>Trang trí đầu xe</td><td>Chịu gió, chịu nắng; cắm xốp ướt hoặc ống nước</td></tr>
<tr><td>Hoa cổng, backdrop, bàn tiệc</td><td>Nhà hàng, tiệc tại nhà</td><td>Số lượng lớn, giá vừa phải, hợp tông chung</td></tr>
</table>
<p>Không phải đám cưới nào cũng cần đủ các hạng mục. Nhiều gia đình chỉ đặt hoa cầm tay, hoa cài áo và hoa bàn thờ, phần trang trí tiệc để nhà hàng lo – cách này gọn và tiết kiệm.</p>'''),
        ('hoa-da-lat-hop-cuoi', 'Hoa Đà Lạt hợp làm hoa cưới', '''
<h3>Hoa chính (tạo điểm nhấn)</h3>
<ul>
<li><strong>Hồng:</strong> loài hoa cưới kinh điển; hồng đỏ và hồng trắng vẫn luôn có mặt trong bó hoa cầm tay vì gắn với tình yêu lãng mạn, trong sáng (Tuổi Trẻ). Hồng Đà Lạt có nhiều màu, từ trắng kem, hồng phấn đến đỏ nhung.</li>
<li><strong>Cát tường (lisianthus):</strong> cánh mỏng như lụa, nhiều tầng, màu trắng, hồng, tím pastel – rất hợp phong cách nhẹ nhàng; bền trong bình và chịu rời nước khá tốt.</li>
<li><strong>Mao lương (ranunculus):</strong> nhiều lớp cánh, tròn xinh, hợp bó tròn nhỏ.</li>
<li><strong>Rum (calla):</strong> dáng thanh, sang; bó rum trắng vài cành là kiểu hoa cưới tối giản rất được chuộng.</li>
<li><strong>Lan:</strong> địa lan, lan hồ điệp cho bó hoa sang trọng, hợp cả áo dài lẫn váy cưới (Tuổi Trẻ); rất bền.</li>
<li><strong>Cẩm tú cầu:</strong> một bông đã to và đầy, tạo khối nhanh; nhưng <strong>rất khát nước</strong>, dễ rũ nếu để khô.</li>
</ul>
<h3>Hoa phụ và lá</h3>
<ul>
<li><strong>Baby (bi), salem, thạch thảo:</strong> lấp khoảng trống, tạo vẻ bồng bềnh; sau cưới có thể phơi khô làm kỷ niệm.</li>
<li><strong>Lá phụ:</strong> lá bạc (bạch đàn), dương xỉ, lá chanh, tùng… làm nền xanh; các kiểu hoa cưới “đồng nội” kết hợp hoa với lá dương xỉ, nguyệt quế, cỏ lan chi cho cảm giác đơn giản, hiện đại (VnExpress).</li>
</ul>'''),
        ('kieu-bo', 'Các kiểu bó hoa cầm tay phổ biến', '''
<table>
<tr><th>Kiểu bó</th><th>Hình dáng</th><th>Hợp với</th><th>Loài hoa hay dùng</th></tr>
<tr><td>Bó tròn</td><td>Hoa xếp sát nhau thành khối tròn gọn</td><td>Váy xòe, áo dài, cô dâu nhỏ người</td><td>Hồng, mao lương, cát tường, cẩm chướng</td></tr>
<tr><td>Bó tự nhiên (đồng nội)</td><td>Hoa và lá xen nhau, cao thấp tự do</td><td>Tiệc ngoài trời, phong cách mộc mạc</td><td>Cát tường, baby, thạch thảo, lá đô la, dương xỉ</td></tr>
<tr><td>Bó thác đổ</td><td>Phần dưới rủ dài như thác</td><td>Váy đuôi dài, sảnh rộng, phong cách cổ điển</td><td>Lan hồ điệp, hồng, lá rủ</td></tr>
<tr><td>Bó dài tối giản</td><td>Vài cành dài cầm ngang tay</td><td>Váy suông, phong cách hiện đại</td><td>Rum (calla), tulip, lan</td></tr>
<tr><td>Bó nhỏ cổ tay / phù dâu</td><td>Bó mini hoặc vòng hoa đeo cổ tay</td><td>Phù dâu, bé cầm hoa</td><td>Baby, hồng nhỏ, cúc pico</td></tr>
</table>
<p><strong>Kích cỡ:</strong> bó hoa nên vừa tay, không che mất phần eo áo cưới trong ảnh. Cô dâu nhỏ người hợp bó tròn nhỏ hoặc bó dài vài cành; bó thác đổ lớn hợp sảnh rộng và váy dài. Hãy nhờ người làm hoa cho cầm thử một bó mẫu cùng cỡ trước ngày cưới để cảm nhận độ nặng – một bó lan hoặc cẩm tú cầu lớn có thể khá nặng khi cầm suốt buổi lễ.</p>
<p><strong>Tay cầm:</strong> cuống thường được quấn ruy băng satin hoặc vải ren hợp màu áo; với bó cần giữ nước lâu, người làm hoa có thể dùng đế giữ nước (holder) có xốp ướt bên trong thay vì bó cuống trần.</p>'''),
        ('tong-mau', 'Chọn tông màu hoa cưới', '''
<ul>
<li><strong>Trắng – kem – xanh lá:</strong> trang nhã, hợp váy cưới trắng, tiệc ngoài trời, phong cách tối giản.</li>
<li><strong>Hồng phấn – đào – kem:</strong> nữ tính, ngọt ngào; dễ phối, ảnh lên da đẹp.</li>
<li><strong>Đỏ – đỏ rượu – hồng đậm:</strong> rực rỡ, hợp áo dài đỏ trong lễ gia tiên và không khí cuối năm.</li>
<li><strong>Tím – xanh nhạt:</strong> cát tường tím, cẩm tú cầu xanh, thạch thảo… lạ mắt, hợp tiệc buổi tối.</li>
</ul>
<p>Mẹo: chụp ảnh áo cưới, áo dài và màu trang trí nhà hàng gửi cho người làm hoa. Một bó hoa đẹp nhất khi hợp với <strong>áo</strong> và <strong>phông nền</strong>, không chỉ đẹp khi đứng riêng. Nếu nhà có lễ gia tiên theo phong tục, nên hỏi ý ông bà, bố mẹ về màu hoa bàn thờ – một số gia đình không thích bàn thờ ngày cưới chỉ toàn hoa trắng, cúc trắng vì gợi không khí tang lễ.</p>'''),
        ('dat-hoa', 'Đặt hoa cưới khi nào và chuẩn bị gì?', '''
<ul>
<li><strong>Chốt kiểu hoa và ngân sách sớm</strong>, nhất là khi cưới vào cao điểm cuối năm âm lịch: giá và nguồn hoa sát Tết thay đổi rất nhanh.</li>
<li><strong>Hoa phải làm sát ngày:</strong> hoa cầm tay thường được bó vào chiều tối hôm trước hoặc sáng sớm ngày cưới. Đừng nhận hoa quá sớm.</li>
<li>Báo trước <strong>giờ rước dâu, giờ làm lễ, giờ chụp ảnh</strong> và nơi tổ chức (trong nhà hay ngoài trời, có máy lạnh không) để người làm hoa chọn loài bền phù hợp.</li>
<li>Có <strong>phương án thay thế</strong>: hoa theo mùa có thể khan đột xuất do thời tiết; dặn người làm hoa được phép đổi loài tương đương cùng tông.</li>
<li>Tự làm hoa: mua hoa trước 1–2 ngày để hoa kịp ngậm nước và nở vừa độ, chuẩn bị kéo sắc, băng keo hoa, ruy băng, xô nước sạch.</li>
</ul>
<p>Nếu muốn tiết kiệm, nhiều tiệm cho thuê hoa cầm tay bằng lụa/vải (VnExpress từng ghi nhận dịch vụ này kèm tiền cọc). Một cách khác là dùng hoa tươi cho bó cầm tay và hoa cài áo – những món xuất hiện trong ảnh cận – còn phần trang trí lớn dùng hoa rẻ hơn hoặc lá xanh.</p>'''),
        ('giu-hoa-tuoi', 'Giữ hoa cưới tươi suốt ngày cưới', '''
<p>Theo kinh nghiệm của các nhà thiết kế hoa cưới, lỗi số một làm hoa héo là <strong>không giữ hoa đủ mát</strong> – hãy đặt hoa ở chỗ râm, mát, tránh nắng trực tiếp bất cứ khi nào có thể. Cụ thể:</p>
<ol>
<li><strong>Luôn để hoa trong nước khi chưa dùng.</strong> Người làm hoa thường giao bó hoa cắm sẵn trong bình nước; giữ nguyên bình và chỉ nhấc ra khi chụp ảnh, làm lễ.</li>
<li><strong>Đặt chỗ mát, râm:</strong> trong phòng có máy lạnh nhưng không ngay luồng gió thổi; tránh để trên taplo, cốp xe, cạnh đèn chụp ảnh nóng.</li>
<li><strong>Cầm phần cuống, không chạm cánh:</strong> dầu và hơi ấm từ tay làm cánh hoa mỏng thâm nhanh.</li>
<li><strong>Không ôm sát người lâu:</strong> hơi nóng cơ thể làm hoa mau rũ; khi đi lại, cầm bó hoa thấp ngang eo.</li>
<li><strong>Có một chiếc bình nước dự phòng</strong> ở nhà hàng: giữa các phần lễ, đặt bó hoa vào nước 15–30 phút.</li>
<li><strong>Ngày nắng nóng:</strong> ưu tiên hồng, cát tường, lan, rum; hạn chế cẩm tú cầu nếu bó hoa phải rời nước lâu, hoặc yêu cầu người làm hoa gắn ống nước ở cuống.</li>
<li><strong>Hoa cài áo</strong> nên làm từ bông nhỏ chắc (hồng nhỏ, baby, cát tường nụ); tránh lily vì phấn vàng dễ dính áo.</li>
</ol>'''),
        ('sau-dam-cuoi', 'Sau đám cưới: giữ bó hoa làm kỷ niệm', '''
<ul>
<li>Ngay sau lễ, <strong>cắt lại gốc và cắm bó hoa vào bình nước sạch</strong> – cấp nước càng sớm hoa càng hồi tốt. Có thể để bó hoa ở nơi mát qua đêm.</li>
<li><strong>Phơi khô:</strong> buộc bó hoa bằng ruy băng mềm và treo ngược ở chỗ khô thoáng, tối (VnExpress); baby, salem, thạch thảo, hồng giữ dáng khá tốt khi khô.</li>
<li>Ép vài cánh hoa vào sổ cưới, hoặc đặt khung kính trưng bày bó hoa khô.</li>
<li>Tách bó hoa thành bình nhỏ tặng lại người thân dự tiệc – vừa đẹp vừa không phí hoa.</li>
</ul>'''),
        ('luu-y', 'Những lưu ý nhỏ nhưng quan trọng', '''
<ul>
<li><strong>Phấn hoa lily</strong> dính vào váy trắng rất khó giặt: nếu dùng lily, tỉa bỏ nhị phấn khi hoa vừa nở.</li>
<li>Kiểm tra bó hoa có <strong>gai, kẽm nhọn</strong> lòi ra ở tay cầm không; quấn ruy băng kín.</li>
<li>Khách hoặc cô dâu dị ứng phấn hoa: chọn hoa ít phấn, ít mùi (hồng, cát tường, lan) thay vì lily, hoa nhiều phấn.</li>
<li>Hoa trang trí bàn tiệc nên <strong>thấp</strong> để khách ngồi đối diện vẫn nhìn thấy nhau.</li>
</ul>'''),
    ],
    faq=[
        ('Hoa Đà Lạt nào bền nhất để làm hoa cưới cầm tay?', 'Hồng, cát tường, lan (địa lan, hồ điệp) và rum là những lựa chọn bền khi phải rời nước vài giờ. Cẩm tú cầu rất đẹp nhưng khát nước, dễ rũ nếu để khô lâu.'),
        ('Nên làm hoa cưới cầm tay trước bao lâu?', 'Hoa cầm tay nên được bó vào chiều tối hôm trước hoặc sáng sớm ngày cưới và giữ trong nước, nơi mát cho đến khi dùng. Nếu tự làm, mua hoa trước 1–2 ngày để hoa kịp ngậm nước.'),
        ('Làm sao để hoa cưới không héo khi chụp ảnh ngoài trời?', 'Giữ bó hoa trong bình nước ở chỗ râm mát, chỉ nhấc ra khi chụp; cầm ở cuống, không ôm sát người; giữa các phần chụp đặt hoa lại vào nước. Ngày nắng nên chọn hoa chịu nhiệt như hồng, lan, cát tường.'),
        ('Có nên dùng hoa lily làm hoa cưới không?', 'Có thể dùng nhưng nên tỉa bỏ nhị phấn khi hoa vừa nở vì phấn vàng dễ dính váy, áo và rất khó giặt. Không nên dùng lily làm hoa cài áo.'),
        ('Giữ bó hoa cưới làm kỷ niệm thế nào?', 'Ngay sau lễ, cắt lại gốc và cắm vào nước. Muốn giữ lâu, buộc bó hoa và treo ngược ở nơi khô thoáng, tối để phơi khô; baby, salem, thạch thảo và hồng giữ dáng khá tốt.'),
    ],
    sources=[
        ('Tuổi Trẻ – Xinh xinh hoa cưới', 'https://tuoitre.vn/xinh-xinh-hoa-cuoi-462553.htm'),
        ('VnExpress – Những kiểu hoa cưới mới nhất', 'https://vnexpress.net/nhung-kieu-hoa-cuoi-moi-nhat-2674655.html'),
        ('VnExpress – Làm đẹp với hoa cưới', 'https://vnexpress.net/lam-dep-voi-hoa-cuoi-2679573.html'),
        ('VnExpress – Mẹo hay cắm hoa đẹp (phơi khô hoa)', 'https://vnexpress.net/meo-hay-cam-hoa-dep-3139185.html'),
        ('Weddingbells – How to care for your bouquet & personal wedding day flowers', 'https://weddingbells.ca/planning/how-to-care-for-your-bouquet-other-personal-wedding-day-flowers/'),
        ('Framed Florals – Wedding flower care (phỏng vấn các nhà thiết kế hoa)', 'https://lacierzporta.squarespace.com/journal/2017/7/10/framed-florals-flowers-wedding-flower-care'),
    ],
    related=[('Hoa cát tường Đà Lạt', '/hoa-cat-tuong-da-lat/'), ('Hoa baby Đà Lạt', '/hoa-baby-da-lat/'), ('Hoa hồng Đà Lạt', '/hoa-hong-da-lat/')],
)
