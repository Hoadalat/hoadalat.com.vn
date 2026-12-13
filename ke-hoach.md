# Kế hoạch hoadalat.com.vn

- Tên miền: hoadalat.com.vn – chủ sở hữu Lê Anh Tuấn, đăng ký 27/04/2020, **hết hạn 27/04/2027** (iNET).
- Mục tiêu: SEO một thời gian → cho thuê / bán khách cho vựa hoa → bán đứt khi có số liệu.
- Khách mua tiềm năng: ~201 đơn vị được cấp quyền dùng nhãn hiệu chứng nhận "Hoa Đà Lạt"; vựa ở chợ Hồ Thị Kỷ, Đầm Sen.

## Pháp lý
- "Hoa Đà Lạt" là nhãn hiệu chứng nhận của UBND tỉnh Lâm Đồng (QĐ 31/2011/QĐ-UBND). Web là trang hướng dẫn độc lập: không tự xưng chính thức, không gắn nhãn lên sản phẩm, chân trang chỉ ghi "trang hướng dẫn độc lập về hoa Đà Lạt, không bán hàng trực tiếp" (anh Tuấn yêu cầu bỏ câu "không phải trang của cơ quan quản lý nhãn hiệu…").
- Không bịa giá; giá hoa biến động mạnh – chỉ ghi giá có nguồn, kèm tháng/năm.

## Tối ưu từ đầu
- Web tĩnh (Cloudflare Pages), tiêu đề ≤ 65 ký tự, mô tả 110–160, 1 H1, schema FAQPage/Article/BreadcrumbList, sitemap, og.png.
- Cụm chủ đề đầu tiên (viết theo thứ tự, đánh [x] khi xong):
  - [x] hoa-tet-da-lat-2027 – Hoa Tết Đà Lạt 2027: loại hoa, thời điểm đặt, cách chưng lâu
  - [ ] mua-hoa-da-lat-si – Mua hoa Đà Lạt sỉ: quy cách bó, đặt hàng, gửi xe
  - [ ] cach-gui-hoa-da-lat-di-xa – Cách gửi hoa Đà Lạt đi xa
  - [ ] hoa-hong-da-lat – Hoa hồng Đà Lạt
  - [ ] hoa-cuc-da-lat – Hoa cúc Đà Lạt
  - [ ] hoa-lily-da-lat – Hoa lily Đà Lạt
  - [ ] hoa-lay-on-da-lat – Hoa lay ơn Đà Lạt
  - [ ] lan-ho-diep-lam-dong – Lan hồ điệp Lâm Đồng
  - [ ] dia-lan-da-lat – Địa lan Đà Lạt
  - [ ] cho-hoa-ho-thi-ky – Chợ hoa Hồ Thị Kỷ (nguồn hoa Đà Lạt ở TP.HCM)
  - [ ] cho-hoa-dam-sen – Chợ hoa Đầm Sen
  - [ ] lang-hoa-thai-phien – Làng hoa Thái Phiên
  - [ ] lang-hoa-van-thanh – Làng hoa Vạn Thành
  - [ ] lich-hoa-da-lat-theo-thang – Lịch hoa Đà Lạt theo tháng
- Liên kết qua lại với ladotravel.com (làng hoa, Festival Hoa).

## Việc chờ anh Tuấn
- Email riêng cho dự án → tài khoản GitHub riêng → repo + Cloudflare Pages.
- Đổi nameserver tên miền sang Cloudflare (iNET), tắt DNSSEC.

## Đã làm
- 13/12/2026: web chạy hoadalat.com.vn (Cloudflare Pages, www→root 301, Always HTTPS), Search Console đã xác minh + gửi sitemap. Lịch viết bài tự động 14:34 hằng ngày.
- Cloudflare Hoadalat có thành viên tuangreencloud@gmail.com (quản trị) – xóa khi bàn giao web.
- Cách viết bài: tạo tools/gen_<ten>.py theo mẫu tools/gen_hoatet2027.py (dùng tools/article.py: build_article, refresh_sitemap, check_links). Trang chủ: sửa sites/hoadalat.json mục bai-viet, build ra /tmp rồi chỉ copy index.html sang site/.
- Anh Tuấn yêu cầu (13/12/2026): KHÔNG viết, không nhắc chủ đề nhãn hiệu chứng nhận "Hoa Đà Lạt" trên web (không bài riêng, không câu hỏi đáp, không mẹo kiểm tra nhãn).
