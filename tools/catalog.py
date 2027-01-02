"""Danh mục bài viết hoadalat.com.vn: tên ngắn, tên khoa học, hình minh họa, nhóm.

group: hoa (hoa cắt cành), lan, chau (hoa chậu, sen đá, hoa khô), cam-nang (hướng dẫn), mua (mùa vụ, mua hoa)
"""
G = {
    'hoa': 'Hoa cắt cành',
    'lan': 'Lan',
    'chau': 'Hoa chậu & hoa khô',
    'cam-nang': 'Chọn, chăm & cắm',
    'mua': 'Mùa hoa & mua hoa',
}

# slug: (tên ngắn, tên khoa học hoặc '', kind, màu chính, màu phụ, nhóm)
C = {
    'hoa-hong-da-lat': ('Hồng', 'Rosa', 'rose', '#c2385f', '#7d1e3c', 'hoa'),
    'hoa-cuc-da-lat': ('Cúc', 'Chrysanthemum', 'chrys', '#f0d36a', '#e9b93a', 'hoa'),
    'hoa-lily-da-lat': ('Lily', 'Lilium', 'lily', '#f3c6d3', '#c2385f', 'hoa'),
    'hoa-lay-on-da-lat': ('Lay ơn', 'Gladiolus', 'spike', '#d8324a', '#f3c6d3', 'hoa'),
    'hoa-cam-chuong-da-lat': ('Cẩm chướng', 'Dianthus', 'carnation', '#e46a8f', '#b0305a', 'hoa'),
    'hoa-dong-tien-da-lat': ('Đồng tiền', 'Gerbera', 'gerbera', '#ee7a3c', '#5a3a1e', 'hoa'),
    'hoa-cat-tuong-da-lat': ('Cát tường', 'Eustoma', 'lisianthus', '#8b6bb8', '#efe8f6', 'hoa'),
    'hoa-cam-tu-cau-da-lat': ('Cẩm tú cầu', 'Hydrangea', 'hydrangea', '#7fa3d6', '#b9a6dc', 'hoa'),
    'lan-vu-nu-da-lat': ('Lan vũ nữ', 'Oncidium', 'cymbidium', '#f2c230', '#9a4a1c', 'lan'),
    'cuc-mam-xoi-da-lat': ('Cúc mâm xôi', 'Chrysanthemum', 'chrys', '#f5c518', '#e08a1e', 'chau'),
    'hoa-cuoi-da-lat': ('Hoa cưới', '', 'bouquet', '#f4f1ea', '#e8a3b8', 'cam-nang'),
    'y-nghia-mau-hoa': ('Ý nghĩa màu hoa', '', 'ranunculus', '#e2507a', '#f6c36a', 'cam-nang'),
    'la-phu-cam-hoa-da-lat': ('Lá phụ cắm hoa', '', 'vase', '#7fa88a', '#c9dccb', 'cam-nang'),
    'hoa-baby-da-lat': ('Baby', 'Gypsophila', 'baby', '#ffffff', '#9fb3a6', 'hoa'),
    'hoa-huong-duong-da-lat': ('Hướng dương', 'Helianthus', 'sunflower', '#e2b340', '#5a3a1e', 'hoa'),
    'hoa-rum-da-lat': ('Rum (calla)', 'Zantedeschia', 'calla', '#f7f4ec', '#e2b340', 'hoa'),
    'hoa-salem-da-lat': ('Salem', 'Limonium', 'statice', '#8b6bb8', '#d6c9ec', 'hoa'),
    'hoa-thach-thao-da-lat': ('Thạch thảo', 'Aster', 'aster', '#9a7cc9', '#9a7cc9', 'hoa'),
    'hoa-tulip-da-lat': ('Tulip', 'Tulipa', 'tulip', '#e0404f', '#f2a0a8', 'hoa'),
    'hoa-mom-soi-da-lat': ('Mõm sói', 'Antirrhinum', 'snap', '#ef8fb0', '#e2b340', 'hoa'),
    'hoa-lavender-da-lat': ('Oải hương', 'Lavandula', 'lavender', '#8f78c4', '#6e58a8', 'hoa'),
    'hoa-thuoc-duoc-da-lat': ('Thược dược', 'Dahlia', 'dahlia', '#d6493b', '#f08a5d', 'hoa'),
    'hoa-hong-mon-da-lat': ('Hồng môn', 'Anthurium', 'anthurium', '#c8243a', '#e2b340', 'hoa'),
    'hoa-dien-vi-da-lat': ('Diên vĩ', 'Iris', 'iris', '#5b5bb5', '#8f8fe0', 'hoa'),
    'hoa-mao-luong-da-lat': ('Mao lương', 'Ranunculus', 'ranunculus', '#f4a38b', '#f8c9b8', 'hoa'),
    'lan-ho-diep-da-lat': ('Lan hồ điệp', 'Phalaenopsis', 'orchid', '#f2d7e6', '#c2385f', 'lan'),
    'dia-lan-da-lat': ('Địa lan', 'Cymbidium', 'cymbidium', '#e9c74a', '#b0305a', 'lan'),
    'hoa-chau-da-lat': ('Hoa chậu', '', 'succulent', '#e46a8f', '#f3c6d3', 'chau'),
    'sen-da-da-lat': ('Sen đá', 'Echeveria', 'succulent', '#8fb59a', '#c98aa8', 'chau'),
    'hoa-trang-nguyen-da-lat': ('Trạng nguyên', 'Euphorbia pulcherrima', 'poinsettia', '#c8243a', '#2c5340', 'chau'),
    'hoa-pang-xe-da-lat': ('Păng-xê', 'Viola', 'pansy', '#7a5bb8', '#e2b340', 'chau'),
    'hoa-bat-tu-da-lat': ('Hoa khô', 'Helichrysum', 'strawflower', '#e6a243', '#c2385f', 'chau'),
    'cach-chon-hoa-tuoi-lau': ('Chọn hoa tươi lâu', '', 'vase', '#e46a8f', '#f0d36a', 'cam-nang'),
    'cach-cam-binh-hoa-tet': ('Cắm bình hoa Tết', '', 'vase', '#d8324a', '#e9b93a', 'cam-nang'),
    'gui-hoa-da-lat-di-xa': ('Gửi hoa đi xa', '', 'box', '#c2385f', '#f0d36a', 'cam-nang'),
    'hoa-tet-da-lat-2027': ('Hoa Tết 2027', '', 'bouquet', '#d8324a', '#e9b93a', 'mua'),
    'festival-hoa-da-lat-2026': ('Festival Hoa 2026', '', 'bouquet', '#c2385f', '#8b6bb8', 'mua'),
    'lich-hoa-da-lat-theo-thang': ('Lịch hoa 12 tháng', '', 'calendar', '#c2385f', '#e2b340', 'mua'),
    'mua-hoa-da-lat-si': ('Mua hoa sỉ', '', 'cart', '#c2385f', '#e2b340', 'mua'),
    'cho-hoa-da-lat': ('Chợ hoa Đà Lạt', '', 'basket', '#c2385f', '#e2b340', 'mua'),
    'hoa-ban-tho-ngay-tet': ('Hoa bàn thờ Tết', '', 'vase', '#e9b93a', '#d8324a', 'cam-nang'),
    'mai-dia-thao-chau-tet': ('Mai địa thảo', 'Impatiens', 'pansy', '#e2446f', '#f6a6bd', 'chau'),
    'cach-cam-hoa-binh-thap': ('Cắm hoa bình thấp', '', 'vase', '#e46a8f', '#7fa88a', 'cam-nang'),
    'hoa-valentine-tang-gi': ('Hoa Valentine', '', 'rose', '#c2385f', '#f3c6d3', 'cam-nang'),
    'hoa-sinh-nhat-tang-gi': ('Hoa sinh nhật', '', 'bouquet', '#ee7a3c', '#e46a8f', 'cam-nang'),
    'lang-hoa-da-lat': ('Làng hoa', '', 'pin', '#c2385f', '#e2b340', 'mua'),
    'hoa-bieu-tet-khach-hang': ('Hoa biếu Tết', '', 'orchid', '#d8324a', '#e9b93a', 'cam-nang'),
    'cuc-hoa-mi-da-lat': ('Cúc họa mi', '', 'aster', '#e6dfcc', '#f0c93a', 'hoa'),
    'lan-hai-da-lat': ('Lan hài', 'Paphiopedilum', 'orchid', '#9a3b4f', '#d8c77a', 'lan'),
    'hoa-khai-truong': ('Hoa khai trương', '', 'basket', '#d8324a', '#e2b340', 'cam-nang'),
    'hoa-tham-nguoi-om': ('Hoa thăm người ốm', '', 'bouquet', '#f0b04a', '#8fbf9a', 'cam-nang'),
    'hoa-8-3-tang-gi': ('Hoa 8/3', '', 'carnation', '#e2507a', '#f6c36a', 'cam-nang'),
    'hoa-phi-yen-da-lat': ('Phi yến', 'Delphinium', 'spike', '#4a6fc2', '#b9c8ee', 'hoa'),
    'hoa-chia-buon': ('Hoa chia buồn', '', 'chrys', '#ece8dc', '#9b8cc4', 'cam-nang'),
    'cach-lam-hoa-kho-tai-nha': ('Làm hoa khô', '', 'strawflower', '#d99a4e', '#9b7bb8', 'cam-nang'),
    'van-tho-chau-tet': ('Cúc vạn thọ', 'Tagetes', 'chrys', '#f39a1e', '#f6c84a', 'chau'),
    'cuc-calimero-chau': ('Cúc calimero', 'Chrysanthemum', 'chrys', '#e8739a', '#f7d36b', 'chau'),
    'cach-bo-hoa-tai-nha': ('Tự bó hoa', '', 'bouquet', '#e46a8f', '#f0d36a', 'cam-nang'),
    'hoa-tang-me': ('Hoa tặng mẹ', '', 'carnation', '#e86a92', '#f4c7d4', 'cam-nang'),
    'hoa-tot-nghiep': ('Hoa tốt nghiệp', '', 'sunflower', '#f2b632', '#7a4a1e', 'cam-nang'),
}


def fig(slug, cls='', label=False):
    from flora import flower
    n, latin, kind, c1, c2, g = C[slug]
    return flower(kind, c1, c2, cls, n if label else '')
