from article import build_article, refresh_sitemap, check_links

A = dict(
    slug='nhan-hieu-hoa-da-lat',
    date='2026-12-13',
    title='Nhãn hiệu chứng nhận “Hoa Đà Lạt” là gì? Ai được dùng',
    desc='Nhãn hiệu chứng nhận “Hoa Đà Lạt” là gì, ai được cấp quyền sử dụng, giấy chứng nhận có hạn bao lâu và người mua nên kiểm tra gì để tránh hoa trôi nổi.',
    h1='Nhãn hiệu chứng nhận “Hoa Đà Lạt”: là gì, ai được dùng, người mua cần biết gì',
    lede='Trên chợ hoa, chữ “hoa Đà Lạt” xuất hiện ở khắp nơi, nhưng <strong>“Hoa Đà Lạt” còn là một nhãn hiệu chứng nhận được bảo hộ</strong>, chỉ những đơn vị được cấp quyền mới được gắn lên sản phẩm. Bài này giải thích ngắn gọn nhãn hiệu này là gì, ai được dùng, và người mua hoa – nhất là shop hoa lấy hàng sỉ – nên kiểm tra gì.',
    sections=[
        ('la-gi', '“Hoa Đà Lạt” là nhãn hiệu chứng nhận, không chỉ là tên gọi', '''
<p>Theo Quy chế quản lý và sử dụng nhãn hiệu chứng nhận “Hoa Đà Lạt” (ban hành kèm Quyết định 31/2011/QĐ-UBND của UBND tỉnh Lâm Đồng):</p>
<ul>
<li><strong>Chủ sở hữu</strong> nhãn hiệu là UBND tỉnh Lâm Đồng; nhãn hiệu được đăng ký tại Cục Sở hữu trí tuệ.</li>
<li><strong>Phạm vi:</strong> áp dụng cho các loại hoa được trồng, sản xuất và kinh doanh tại Đà Lạt và vùng phụ cận; vùng trồng của từng loại hoa được xác định bằng bản đồ do cơ quan có thẩm quyền phê duyệt.</li>
<li><strong>Sản phẩm:</strong> hoa tươi (nhóm 31 theo bảng phân loại nhãn hiệu).</li>
</ul>
<p>Nói cách khác, ai cũng có thể nói mình bán “hoa từ Đà Lạt”, nhưng chỉ đơn vị được cấp giấy chứng nhận mới được dùng <em>nhãn hiệu</em> “Hoa Đà Lạt” (tên và logo) trên bao bì, phương tiện kinh doanh, quảng cáo.</p>'''),
        ('ai-duoc-dung', 'Ai được cấp quyền sử dụng?', '''
<ul>
<li><strong>Đối tượng:</strong> doanh nghiệp, hợp tác xã, tổ hợp tác, hộ gia đình và cá nhân chuyên trồng, sản xuất, kinh doanh hoa trong khu vực.</li>
<li><strong>Điều kiện:</strong> tuân thủ các yêu cầu kỹ thuật từ khâu trồng đến kinh doanh, cam kết thực hiện đúng nội dung giấy chứng nhận và được cơ quan quản lý cấp giấy.</li>
<li><strong>Thủ tục:</strong> nộp đơn theo mẫu; cơ quan quản lý kiểm tra thực tế, lấy mẫu trong khoảng 15 ngày làm việc, rồi quyết định cấp hoặc từ chối (có nêu lý do) trong khoảng 20 ngày làm việc tiếp theo.</li>
<li><strong>Thời hạn:</strong> giấy chứng nhận có hiệu lực <strong>3 năm</strong>, được cấp lại khi hết hạn, mất hoặc hỏng.</li>
</ul>
<p class="note">Quy chế năm 2011 giao UBND thành phố Đà Lạt làm cơ quan quản lý. Sau khi sắp xếp đơn vị hành chính năm 2025, đầu mối quản lý có thể đã thay đổi – nếu bạn là nhà vườn muốn đăng ký, hãy hỏi Sở Khoa học và Công nghệ Lâm Đồng để biết nơi nộp hồ sơ hiện nay. Năm 2026, báo chí đưa tin tỉnh đang tái khởi động việc cấp quyền sử dụng nhãn hiệu này.</p>'''),
        ('cach-dung', 'Nhãn hiệu được dùng thế nào?', '''
<ul>
<li>Phải thể hiện đủ <strong>tên và logo</strong> “Hoa Đà Lạt”, và chỉ dùng cho đúng loại hoa đã được cấp phép.</li>
<li>Có thể dùng kèm nhãn riêng của doanh nghiệp, nhưng nhãn “Hoa Đà Lạt” không được dùng làm nhãn chính thay cho nhãn của đơn vị.</li>
<li>Tem, nhãn do cơ quan quản lý cung cấp.</li>
<li><strong>Không được</strong> tự ý chuyển giao quyền sử dụng cho người khác dưới bất kỳ hình thức nào, kể cả giữa công ty mẹ và công ty con; không được dùng gây hiểu sai, gây nhầm lẫn cho người tiêu dùng.</li>
<li>Đơn vị vi phạm có thể bị tạm đình chỉ hoặc tước quyền sử dụng; cơ quan quản lý kiểm tra định kỳ không quá 3 lần/năm mỗi đơn vị.</li>
</ul>'''),
        ('vi-sao', 'Vì sao người mua hoa nên quan tâm?', '''
<p>Mấy năm gần đây hoa nhập khẩu (đỗ quyên, địa lan, hồ điệp, hoa hồng…) vào Việt Nam rất nhiều. Báo Lâm Đồng phản ánh tình trạng <strong>mập mờ nguồn gốc</strong>, có nơi lợi dụng uy tín “hoa Đà Lạt” để bán hoa ngoại. Hiệp hội Hoa Đà Lạt cho rằng hướng đi lâu dài là nâng chất lượng hoa nội địa và minh bạch nguồn gốc, chứ không phải “đóng cửa” với hoa ngoại.</p>
<p>Với người mua lẻ, điều này chủ yếu ảnh hưởng tới độ bền và giá trị món hoa. Với <strong>shop hoa, nhà hàng, đơn vị sự kiện</strong> lấy hàng sỉ, nguồn gốc rõ ràng giúp bạn tư vấn đúng cho khách và tránh rủi ro uy tín.</p>'''),
        ('kiem-tra', 'Khi mua hoa, nên kiểm tra gì?', '''
<ul>
<li>Hỏi người bán hoa trồng ở đâu (vườn, xã/phường nào) và có <strong>giấy chứng nhận quyền sử dụng nhãn hiệu “Hoa Đà Lạt”</strong> không; nếu có, đề nghị xem giấy và kiểm tra còn trong thời hạn 3 năm, đúng loại hoa đang bán.</li>
<li>Để ý tem, nhãn trên bao bì có đủ tên và logo, không phải chữ “Đà Lạt” in tự phát.</li>
<li>Với đơn hàng sỉ, ghi rõ nguồn gốc mong muốn trong thỏa thuận mua bán.</li>
<li>Hoa không có nhãn chứng nhận không có nghĩa là hoa kém – nhiều nhà vườn Đà Lạt chưa đăng ký nhãn. Nhãn là một bằng chứng thêm về nguồn gốc, không phải thước đo duy nhất về chất lượng.</li>
</ul>'''),
    ],
    faq=[
        ('Nhãn hiệu chứng nhận “Hoa Đà Lạt” thuộc về ai?', 'Chủ sở hữu là UBND tỉnh Lâm Đồng. Nhãn hiệu được đăng ký tại Cục Sở hữu trí tuệ và áp dụng cho hoa tươi trồng, sản xuất, kinh doanh tại Đà Lạt và vùng phụ cận.'),
        ('Ai được dùng nhãn hiệu “Hoa Đà Lạt”?', 'Doanh nghiệp, hợp tác xã, tổ hợp tác, hộ gia đình và cá nhân trồng, sản xuất, kinh doanh hoa trong khu vực, đáp ứng yêu cầu kỹ thuật và được cơ quan quản lý cấp giấy chứng nhận.'),
        ('Giấy chứng nhận quyền sử dụng nhãn hiệu “Hoa Đà Lạt” có thời hạn bao lâu?', 'Theo quy chế năm 2011, giấy chứng nhận có hiệu lực 3 năm và được cấp lại khi hết hạn, mất hoặc hỏng.'),
        ('Có được tự in chữ “Hoa Đà Lạt” lên bao bì không?', 'Không. Tên và logo nhãn hiệu chỉ được dùng bởi đơn vị đã được cấp quyền, cho đúng loại hoa đã được cấp phép; tem, nhãn do cơ quan quản lý cung cấp.'),
        ('Muốn đăng ký nhãn hiệu “Hoa Đà Lạt” thì hỏi ở đâu?', 'Quy chế năm 2011 giao UBND thành phố Đà Lạt quản lý; sau sắp xếp đơn vị hành chính năm 2025, nên liên hệ Sở Khoa học và Công nghệ Lâm Đồng để biết nơi nộp hồ sơ hiện nay.'),
    ],
    sources=[
        ('Quyết định 31/2011/QĐ-UBND – Quy chế quản lý và sử dụng nhãn hiệu chứng nhận “Hoa Đà Lạt” (hethongphapluat.com)', 'https://hethongphapluat.com/quyet-dinh-31-2011-qd-ubnd-ve-quy-che-quan-ly-va-su-dung-nhan-hieu-chung-nhan-hoa-da-lat-do-tinh-lam-dong-ban-hanh.html'),
        ('Văn bản Quyết định 31/2011/QĐ-UBND (caselaw.vn)', 'https://caselaw.vn/van-ban-phap-luat/190092-quyet-dinh-so-31-2011-qd-ubnd-ngay-22-06-2011-ve-quy-che-quan-ly-va-su-dung-nhan-hieu-chung-nhan-hoa-da-lat-do-tinh-lam-dong-ban-hanh'),
        ('Báo Lâm Đồng – Bài toán thương hiệu hoa Đà Lạt trước làn sóng hoa ngoại (2/2026)', 'https://baolamdong.vn/bai-toan-thuong-hieu-hoa-da-lat-truoc-lan-song-hoa-ngoai-426222.html'),
        ('Thương hiệu & Công luận – Lâm Đồng giữ vững thương hiệu Hoa Đà Lạt trước áp lực hoa nhập khẩu', 'https://thuonghieucongluan.com.vn/lam-dong-giu-vung-thuong-hieu-hoa-da-lat-truoc-ap-luc-hoa-nhap-khau-a306394.html'),
    ],
    related=[('Hoa Tết Đà Lạt 2027: chọn hoa gì, đặt khi nào, chưng sao cho lâu', '/hoa-tet-da-lat-2027/'),
             ('Trang chủ: các loại hoa, làng hoa và nơi mua hoa Đà Lạt', '/')],
)

if __name__ == '__main__':
    print(build_article(A))
    print('sitemap:', refresh_sitemap())
    print('links:', check_links())
