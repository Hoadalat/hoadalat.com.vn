from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='lan-ho-diep-da-lat',
    date='2026-12-19',
    title='Lan hồ điệp Đà Lạt: cách chọn chậu đẹp, chăm hoa bền nhiều tháng',
    desc='Lan hồ điệp Đà Lạt – Lâm Đồng: cách chọn chậu nhiều nụ, rễ khỏe; tưới, ánh sáng, nhiệt độ; xử lý rụng nụ, úng rễ; chăm sau Tết cho ra hoa lại và lưu ý mua sỉ.',
    h1='Lan hồ điệp Đà Lạt: cách chọn chậu đẹp, chăm cho hoa bền nhiều tháng và ra hoa lại',
    lede='Lan hồ điệp (<em>Phalaenopsis</em>) là hoa Tết cao cấp được mua nhiều nhất hiện nay, và Lâm Đồng là vùng sản xuất hồ điệp hàng đầu cả nước. Điểm mạnh của hồ điệp là <strong>chưng được rất lâu</strong> – nhiều tuần, có khi vài tháng – nếu bạn <strong>chọn đúng chậu</strong> và <strong>không tưới quá tay</strong>, lỗi phổ biến nhất khiến lan rụng nụ, thối rễ. Bài này hướng dẫn từ lúc chọn mua đến chăm sau Tết.',
    sections=[
        ('dac-diem', 'Lan hồ điệp Lâm Đồng: vùng trồng và mùa vụ', '''
<p>Theo Hiệp hội Hoa Đà Lạt (đầu tháng 2/2026), toàn tỉnh Lâm Đồng có khoảng <strong>80 ha</strong> trồng lan hồ điệp, sản lượng khoảng <strong>16 triệu chậu mỗi năm</strong>; gần 14,2 triệu chậu bán trong nước và hơn 1,8 triệu chậu xuất khẩu. Riêng Tết Bính Ngọ 2026, khoảng 11 triệu chậu được tiêu thụ. Hồ điệp được trồng nhiều ở D’ran, Lâm Hà, Đơn Dương, Di Linh và quanh Đà Lạt.</p>
<p>Hồ điệp ở Lâm Đồng phần lớn được trồng trong nhà màng, nhà kính công nghệ cao, điều khiển nhiệt độ để cây ra hoa đúng dịp. Báo Lâm Đồng (2/2026) kể một nhà vườn ở xã Đơn Dương đưa ra thị trường Tết 2026 hơn 40.000 chậu với hơn 30 màu, chủ đạo là hồng, trắng, vàng và xanh. Nhờ kỹ thuật này, theo VnBusiness, nhà vườn có thể cung cấp hoa từ đầu tháng Chạp và kéo dài đến sau Tết.</p>
<p>Giá rất khác nhau tùy số cành, màu, kiểu ghép chậu. Báo Nông nghiệp và Môi trường (2/2026) ghi nhận mỗi chậu dao động từ vài trăm nghìn đến vài triệu đồng; báo Thanh tra (2/2026) ghi nhận giá lan hồ điệp quanh 200.000–300.000 đồng/cành ở thời điểm đó. Hãy hỏi giá theo cành và theo kiểu chậu cụ thể.</p>'''),
        ('cac-loai', 'Các loại hồ điệp thường gặp', '''
<table>
<tr><th>Loại</th><th>Đặc điểm</th><th>Hay dùng</th></tr>
<tr><td>Hồ điệp bông to (cành dài)</td><td>Bông lớn, cành cong dài, màu trắng, tím, hồng, vàng</td><td>Chậu ghép 5–20 cành chưng Tết, tặng đối tác</td></tr>
<tr><td>Hồ điệp mini</td><td>Bông nhỏ, cành ngắn, chậu nhỏ</td><td>Bàn làm việc, quà nhỏ</td></tr>
<tr><td>Hồ điệp vân, đốm, viền</td><td>Cánh có vân sọc, chấm hoặc viền màu khác</td><td>Người thích lạ mắt</td></tr>
<tr><td>Hồ điệp màu đặc biệt (xanh, cam, “đột biến”)</td><td>Số lượng ít, giá cao hơn</td><td>Chơi sưu tầm, chậu cao cấp</td></tr>
<tr><td>Cành hồ điệp cắt</td><td>Cắt khỏi cây, cắm nước hoặc ống nước</td><td>Cắm bình, hoa sự kiện, hoa cưới</td></tr>
</table>
<p>Lưu ý: một số hoa “xanh dương” trên thị trường là hoa trắng được nhuộm màu; màu nhuộm thường không giữ được ở những lứa hoa sau.</p>'''),
        ('chon-hoa', 'Cách chọn chậu lan hồ điệp', '''
<h3>Nhìn cành và bông</h3>
<ul>
<li><strong>Số nụ:</strong> chọn cành còn 2–4 nụ ở đầu ngọn. Cành đã nở hết sẽ đẹp ngay nhưng tàn sớm hơn.</li>
<li><strong>Cánh hoa:</strong> dày, bóng, căng; không nhăn mép, không vết thâm nâu hay đốm úng nước.</li>
<li><strong>Dáng cành:</strong> cong đều, bông xếp so le, khoảng cách giữa các bông đều nhau.</li>
<li><strong>Nụ:</strong> căng, không vàng, không héo cuống – nụ vàng thường sẽ rụng.</li>
</ul>
<h3>Nhìn lá và rễ</h3>
<ul>
<li><strong>Lá:</strong> mỗi cây 3–5 lá, xanh dày, cứng, không nhăn nheo (nhăn là dấu hiệu rễ yếu hoặc thiếu nước kéo dài), không đốm vàng, không vết thối.</li>
<li><strong>Rễ:</strong> nếu cây trồng chậu nhựa trong, rễ khỏe màu xanh bạc (khô) hoặc xanh lục (vừa tưới), chắc tay. Rễ nâu đen, mềm nhũn là đã úng.</li>
<li><strong>Giá thể:</strong> thường là dớn (rêu) hoặc vỏ thông; không có mùi chua, không ướt sũng.</li>
</ul>
<h3>Chậu ghép</h3>
<p>Chậu chưng Tết thường là nhiều cây ghép chung một chậu sứ. Khi mua, hỏi người bán:</p>
<ul>
<li>Mỗi cây có còn nguyên bầu (chậu nhựa nhỏ) bên trong không – nên chọn loại còn bầu riêng để dễ tưới và tách ra sau Tết.</li>
<li>Bên trong có lót xốp, rêu trang trí thế nào – rêu quá dày dễ giữ nước làm úng.</li>
<li>Có bảo hành rụng nụ, rụng hoa trong vài ngày đầu không (nhiều cửa hàng có chính sách này).</li>
</ul>
<h3>Mua sỉ hồ điệp</h3>
<ul>
<li>Hỏi phân loại cây (số lá, chiều dài cành, số bông), màu, tình trạng nụ và ngày xuất vườn.</li>
<li>Hỏi cách đóng thùng (mỗi cây bọc túi, cố định cành bằng que và kẹp), xe có điều hòa hay không.</li>
<li>Hàng đi xa nên chọn cây có 2–3 bông nở, còn nhiều nụ để chịu được vận chuyển.</li>
</ul>'''),
        ('cham-soc', 'Cách chăm lan hồ điệp trong thời gian chưng', '''
<h3>Tưới nước: ít mà đúng lúc</h3>
<ul>
<li>Chỉ tưới khi giá thể <strong>gần khô</strong>: lấy tay ấn thử lớp rêu phía trên thấy khô, hoặc nhấc bầu thấy nhẹ. Trong nhà máy lạnh hay phòng mát, thường khoảng 5–7 ngày một lần; nơi nóng, thoáng thì có thể nhanh hơn.</li>
<li>Tưới vào gốc, vào giá thể; <strong>không để nước đọng ở nách lá và đọt</strong> vì dễ thối nhũn.</li>
<li>Với chậu ghép: tưới từng bầu một lượng nhỏ, đừng đổ cả ca nước vào chậu sứ không có lỗ thoát.</li>
<li>Tốt nhất tưới buổi sáng để lá kịp khô trước tối.</li>
</ul>
<h3>Ánh sáng và vị trí</h3>
<ul>
<li>Hồ điệp ưa <strong>ánh sáng tán xạ</strong>: gần cửa sổ có rèm, phòng khách sáng. Không để nắng chiếu trực tiếp vì cháy lá, héo bông.</li>
<li>Tránh luồng gió điều hòa thổi thẳng, gió quạt mạnh, gần bếp hay nơi có hơi nóng.</li>
<li>Đã đặt chỗ ổn thì <strong>hạn chế di chuyển, xoay chậu</strong>: hồ điệp quay bông về phía sáng, đổi hướng liên tục làm cành vặn và nụ dễ rụng.</li>
</ul>
<h3>Nhiệt độ</h3>
<p>Hồ điệp chưng bền nhất ở nơi mát vừa phải; phòng quá nóng làm bông nở nhanh, tàn nhanh, phòng quá lạnh hay gió lạnh lùa làm nụ vàng, rụng. Không đặt chậu sát cửa kính lạnh ban đêm hay ngoài hiên có gió.</p>
<h3>Không cần bón phân khi đang có hoa</h3>
<p>Trong thời gian chưng hoa, không cần bón thêm. Nếu muốn chăm tiếp sau Tết, bắt đầu bón loãng khi cây ra lá, rễ mới (xem phần dưới).</p>'''),
        ('sau-tet', 'Chăm hồ điệp sau Tết cho ra hoa lại', '''
<ol>
<li><strong>Khi hoa tàn hết:</strong> cắt cành hoa. Có thể cắt sát gốc cho cây dồn sức nuôi lá, rễ; hoặc cắt phía trên mắt ngủ thứ 2–3 của cành để cây có thể ra nhánh hoa phụ (cây yếu thì nên cắt sát gốc).</li>
<li><strong>Tách cây ra khỏi chậu ghép</strong>, để từng bầu riêng. Kiểm tra rễ, cắt bỏ rễ thối.</li>
<li><strong>Thay giá thể</strong> nếu rêu đã mục, chua (thường mỗi 1–2 năm). Dùng vỏ thông hoặc dớn sạch.</li>
<li><strong>Bón phân loãng</strong> chuyên dùng cho lan, theo đúng liều trên bao bì, khoảng 1–2 tuần một lần khi cây đang ra lá, rễ.</li>
<li><strong>Để ra hoa lại:</strong> hồ điệp thường cần một giai đoạn đêm mát hơn ban ngày rõ rệt để kích thích ra cành hoa. Ở Đà Lạt điều này khá tự nhiên; ở nơi nóng thì khó hơn, hoa lần sau thường ít và nhỏ hơn hàng nhà vườn.</li>
</ol>
<p>Thực tế, với người chơi ở vùng nóng, việc giữ cây sống khỏe sau Tết đã là thành công; ra hoa lại là phần thưởng thêm.</p>'''),
        ('luu-y', 'Lưu ý và cách xử lý lỗi thường gặp', '''
<table>
<tr><th>Hiện tượng</th><th>Nguyên nhân hay gặp</th><th>Xử lý</th></tr>
<tr><td>Nụ vàng, rụng</td><td>Đổi chỗ, gió lạnh/nóng, thiếu sáng, tưới quá nhiều, gần trái cây chín</td><td>Đặt cố định nơi sáng dịu, tránh gió; giảm tưới; để xa mâm ngũ quả</td></tr>
<tr><td>Bông héo, rũ sớm</td><td>Phòng quá nóng, nắng chiếu, thiếu nước lâu ngày</td><td>Chuyển nơi mát; kiểm tra giá thể</td></tr>
<tr><td>Lá vàng ở gốc, nhũn</td><td>Úng nước, nước đọng nách lá</td><td>Ngưng tưới, dốc nước, để thoáng; tách cây kiểm tra rễ</td></tr>
<tr><td>Lá nhăn, mềm</td><td>Rễ hỏng (do úng hoặc khô kéo dài)</td><td>Kiểm tra rễ, cắt rễ hỏng, trồng lại giá thể mới</td></tr>
<tr><td>Đốm đen, đốm nâu trên lá</td><td>Nấm, vi khuẩn do ẩm ướt kéo dài</td><td>Cắt phần bệnh, giữ lá khô; hỏi cửa hàng vật tư về thuốc phù hợp</td></tr>
</table>
<ul>
<li><strong>Vật nuôi:</strong> nên để chậu xa tầm chó mèo: chúng hay gặm lá, cào rêu, có thể ăn phải phân bón hay thuốc trên giá thể, vừa hại vật nuôi vừa hỏng cây.</li>
<li><strong>Vận chuyển:</strong> cố định cành bằng que và kẹp, bọc túi giấy hoặc túi lưới, xếp thùng đứng; tránh nắng và lạnh đột ngột.</li>
</ul>
<p>Muốn tìm hiểu thêm về địa lan – loại lan Tết “anh em” với hồ điệp – xem bài <a href="/dia-lan-da-lat/">Địa lan Đà Lạt</a>. Tổng quan các loại hoa Tết có trong bài <a href="/hoa-tet-da-lat-2027/">Hoa Tết Đà Lạt 2027</a>.</p>'''),
    ],
    faq=[
        ('Lan hồ điệp chưng Tết được bao lâu?', 'Nếu chọn chậu còn nhiều nụ và chăm đúng (ít tưới, sáng dịu, mát, không di chuyển), hồ điệp có thể đẹp nhiều tuần, có khi kéo dài một đến vài tháng.'),
        ('Bao lâu tưới lan hồ điệp một lần?', 'Chỉ tưới khi giá thể gần khô; trong phòng mát thường khoảng 5–7 ngày một lần. Tưới vào gốc, không để nước đọng ở nách lá.'),
        ('Vì sao lan hồ điệp bị rụng nụ?', 'Thường do đổi chỗ liên tục, gió lạnh hoặc nóng thổi trực tiếp, thiếu sáng, tưới quá nhiều hoặc đặt gần trái cây chín.'),
        ('Có nên cắt cành lan hồ điệp sau khi hoa tàn?', 'Nên. Cây yếu thì cắt sát gốc để dồn sức nuôi lá, rễ; cây khỏe có thể cắt trên mắt ngủ thứ 2–3 để có cơ hội ra nhánh hoa phụ.'),
        ('Lan hồ điệp Lâm Đồng có sản lượng bao nhiêu?', 'Theo Hiệp hội Hoa Đà Lạt (2/2026), Lâm Đồng có khoảng 80 ha lan hồ điệp, sản lượng khoảng 16 triệu chậu mỗi năm, hơn 1,8 triệu chậu xuất khẩu.'),
        ('Lan hồ điệp có nên để gần chó mèo không?', 'Không nên. Vật nuôi hay gặm lá, cào giá thể và có thể ăn phải phân bón hay thuốc trên rêu; hãy đặt chậu ở chỗ chúng không với tới.'),
    ],
    sources=[
        ('Báo Nông nghiệp và Môi trường – Lan hồ điệp Lâm Đồng khoe sắc đón xuân (2/2026)', 'https://nongnghiepmoitruong.vn/video/lan-ho-diep-lam-dong-khoe-sac-don-xuan-tv797524.html'),
        ('Báo Lâm Đồng – Lan hồ điệp Lâm Đồng giữ vững thị trường hoa Tết (2/2026)', 'https://baolamdong.vn/lan-ho-diep-lam-dong-giu-vung-thi-truong-hoa-tet-423629.html'),
        ('Thanh tra – Lâm Đồng tất bật chuẩn bị đưa ra thị trường Tết các loài hoa cao cấp (2/2026)', 'https://thanhtra.com.vn/tieu-dung-AA9F50895/lam-dong-tat-bat-chuan-bi-dua-ra-thi-truong-tet-cac-loai-hoa-cao-cap-fd5a1ad20.html'),
        ('VnBusiness – Thủ phủ lan Đà Lạt tăng ca xuất những lô hàng Tết', 'https://vnbusiness.vn/thu-phu-lan-da-lat-tang-ca-tat-bat-xuat-nhung-lo-hang-tet.html'),
        ('Báo Lâm Đồng – Mang hương sắc xứ ngàn hoa vào hồn Tết Việt (2/2026)', 'https://baolamdong.vn/mang-huong-sac-xu-ngan-hoa-vao-hon-tet-viet-423655.html'),
        ('Báo Lâm Đồng – Khai mạc triển lãm hoa lan hồ điệp quốc tế (12/2026)', 'https://baolamdong.vn/lam-dong-khai-mac-trien-lam-hoa-lan-ho-diep-quoc-te-479130.html'),
    ],
    related=[('Festival Hoa Đà Lạt 2026: lịch ngắm hoa', '/festival-hoa-da-lat-2026/'),
             ('Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào', '/hoa-tet-da-lat-2027/'),
             ('Địa lan Đà Lạt: chọn và chăm', '/dia-lan-da-lat/')],
)

if __name__ == '__main__':
    print(build_article(A))
