# Nhật ký giữ - sửa - loại bỏ: trang Bình Giọt Sương

Họ tên: Phạm Ngọc Duy
Lớp: HN-KS26-CNTT3

| Đoạn mã (tệp, dòng) | Quyết định | Lý do | Bằng chứng |
|---|---|---|---|
| * { box-sizing: border-box; margin: 0; padding: 0; } (css/style.css, dòng 2 đến 6) | Giữ | Quy tắc khởi tạo đúng yêu cầu; thẻ rộng 20rem tính cả đệm và viền | Ngăn Computed của .product-card: box-sizing: border-box, hình hộp ghi bề rộng 320px |
| body { font-family: Manrope, Arial, sans-serif; ... } (css/style.css, dòng 8 đến 14) | Giữ | Đúng phông, cỡ chữ 1rem, line-height: 1.6, màu chữ #1f2a30 và nền #f4f8f9 theo bảng thiết kế | Ngăn Computed của body: font-size: 16px, line-height: 25.6px, color: rgb(31, 42, 48), background-color: rgb(244, 248, 249) |
| .site-header { position: sticky; z-index: 10; ... } (css/style.css, dòng 17 đến 23) | Sửa | Thiếu top: 0; nên phần đầu trang không bám vào mép trên khi cuộn trang | Khi cuộn xuống ở chế độ 390 px và 1280 px, header trôi mất lên trên; sau khi thêm top: 0;, ngăn Computed báo top: 0px và header dính mép trên màn hình |
| .product-list { position: relative; } (css/style.css, dòng 69 đến 71) | Loại bỏ | Đặt sai phần tử neo cho .badge, khiến cả hai nhãn "SALE 30%" chồng lên nhau ở góc trên bên phải của cả danh sách | So trang ở 390 px và 1280 px: hai nhãn nằm đè lên nhau phía trên tiêu đề "Sản phẩm" thay vì nằm trên từng thẻ bình |
| .product-card { ... height: 22rem; ... } (css/style.css, dòng 74 đến 83) | Sửa | Cần thêm position: relative; để làm điểm tựa cho .badge, và bỏ height: 22rem; để nội dung thẻ 3 không bị tràn viền dưới | Ngăn Computed của thẻ 3 (Cốc giữ nhiệt): nội dung dài khiến dòng giá bán tràn xuống ngoài hộp 352px (22rem). Sau khi bỏ height và thêm position: relative;, chữ nằm gọn trong thẻ và nhãn bám đúng góc phải trên của từng thẻ giảm giá |
| .badge { position: absolute; top: 0.75rem; right: 0.75rem; ... } (css/style.css, dòng 108 đến 119) | Giữ | Đúng màu nền #c2410c, chữ trắng #ffffff, đệm, bo góc và khoảng cách 0.75rem theo yêu cầu | Ngăn Computed của .badge: padding: 4px 10px, border-radius: 16px, font-size: 13px, top: 12px, right: 12px |

## Công cụ nào thấy vấn đề nào

| Vấn đề (tệp, dòng) | Script | Trình kiểm W3C | DevTools (Styles, Computed, hình hộp) | So với yêu cầu ở 390 px và 1280 px, có cuộn trang |
|---|---|---|---|---|
| .site-header thiếu top: 0; (css/style.css, dòng 17–23) | không | không | thấy (top: auto trong Computed) | thấy (khi cuộn header bị trôi mất) |
| .product-list giữ position: relative; sai chỗ (css/style.css, dòng 69–71) | không | không | thấy (.badge neo vào .product-list) | thấy (2 nhãn SALE 30% chồng lên nhau ngoài thẻ) |
| .product-card thiếu position: relative; và khóa height: 22rem; (css/style.css, dòng 74–83) | không | không | thấy (hộp cố định 352px, chữ tràn ra ngoài) | thấy (giá thẻ 3 tràn xuống dưới viền thẻ ở 390 px và 1280 px) |

## Việc dùng AI (bỏ trống nếu không dùng)

- Tôi đã hỏi: Nhờ giải thích các lỗi CSS trong trang Bình Giọt Sương khi đối chiếu với yeu_cau_gui_ai.md (sticky header, định vị nhãn .badge và chiều cao thẻ sản phẩm).
- Đề xuất tôi giữ, và cách tôi kiểm chứng: Giữ 3 sửa đổi gồm thêm top: 0; cho .site-header, chuyển position: relative; từ .product-list sang .product-card, và xóa height: 22rem; ở .product-card. Đã kiểm chứng lại bằng DevTools ở 390 px và 1280 px có cuộn trang, kiểm W3C và chạy python kiem_tra.py.
- Đề xuất tôi loại, và vì sao: Không sửa đổi cấu trúc thẻ <p class="price-old"> sang <del> hay viết lại toàn bộ tệp CSS/HTML để giữ đúng cấu trúc gốc của bài và tránh phát sinh thay đổi ngoài yêu cầu.