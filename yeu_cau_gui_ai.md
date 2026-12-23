# Yêu cầu bạn Thảo đã gửi cho trợ lý AI

Thảo chép nguyên văn yêu cầu dưới đây vào một trợ lý AI, nhận về hai tệp `index.html` và `css/style.css` nằm cạnh tệp này (ảnh trong `images/` do Thảo tự thêm). Cửa hàng, sản phẩm và mọi tên trong bài là hư cấu.

> Viết giúp mình trang giới thiệu sản phẩm cho quầy "Bình Giọt Sương" (bình và cốc giữ nhiệt bán ở nhà ăn của trường). Chỉ dùng HTML và một tệp CSS ngoài `css/style.css`, không JavaScript, không thư viện ngoài, chỉ Google Fonts. Không dùng Flexbox, Grid, `float`, media query, bảng để chia cột. Tệp CSS mở đầu bằng quy tắc `* { box-sizing: border-box; margin: 0; padding: 0; }`, cỡ chữ ghi bằng rem. Trang có: phần đầu trang (tên quầy và thanh điều hướng Sản phẩm, Bảo hành, Liên hệ); phần giới thiệu; mục Sản phẩm gồm ba thẻ (hai bình đang giảm 30% có nhãn "SALE 30%", giá gốc gạch ngang và giá giảm; một cốc không giảm giá); mục Bảo hành; mục Liên hệ; chân trang. Đặt tên lớp tiếng Anh theo vai trò: `site-header`, `site-name`, `intro`, `intro-title`, `intro-text`, `product-list`, `product-card`, `product-name`, `product-desc`, `price-old`, `price`, `badge`. Làm đúng bản thiết kế sau:

## Bản thiết kế của trang

| Tên màu | Mã | Dùng cho |
|---|---|---|
| Nền trang | `#f4f8f9` | nền cả trang |
| Chữ chính | `#1f2a30` | chữ thân bài |
| Xanh ngọc đậm (màu chính) | `#11606b` | tên quầy, liên kết điều hướng, tiêu đề trang, tiêu đề mục, tên sản phẩm |
| Trắng | `#ffffff` | nền phần đầu trang, nền thẻ, chữ nhãn |
| Xanh nhạt | `#e1f0f2` | nền phần giới thiệu |
| Cam đất | `#c2410c` | nền nhãn, chữ giá bán |
| Chữ phụ | `#4f5d63` | câu mô tả, giá gốc, chân trang |
| Viền | `#d3e0e3` | viền thẻ, viền dưới phần đầu trang |

Phông: Manrope (Google Fonts) độ đậm 400 và 700, danh sách dự phòng `Manrope, Arial, sans-serif`.

| Thành phần | Yêu cầu |
|---|---|
| Thân trang | 1rem, dòng cao 1.6, chữ chính, nền trang |
| Phần đầu trang | nền trắng, đệm 0.75rem 1rem, viền dưới 2px nét liền màu viền; luôn ở mép trên màn hình khi cuộn, nằm trên các thẻ, lúc mới mở không che chữ nào |
| Tên quầy | 1.375rem, 700, xanh ngọc đậm |
| Liên kết điều hướng | lề phải 1rem, 700, bỏ gạch chân, xanh ngọc đậm |
| Nội dung chính, chân trang | rộng 90%, nằm giữa |
| Tiêu đề mục | 1.5rem, xanh ngọc đậm, lề dưới 1rem; mỗi mục cách mục trên 2rem |
| Phần giới thiệu | nền xanh nhạt, đệm 1.5rem 1.25rem, bo góc 12px; tiêu đề 1.75rem dòng cao 1.3 |
| Thẻ sản phẩm | rộng 20rem, nằm giữa, cách thẻ dưới 1.5rem, đệm 1rem, viền 1px nét liền màu viền, bo góc 12px, bóng đổ `0 2px 10px rgba(17, 96, 107, 0.18)`, nền trắng |
| Tên sản phẩm | 1.125rem, xanh ngọc đậm, cách ảnh 0.5rem |
| Câu mô tả | 0.9375rem, chữ phụ, lề 0.25rem 0 0.5rem |
| Giá gốc | 0.9375rem, gạch ngang, chữ phụ |
| Giá bán | 1.125rem, 700, cam đất |
| Nhãn "SALE 30%" | ở góc trên bên phải của thẻ đang giảm giá, cách bên trong viền trên và viền phải 0.75rem, không đẩy nội dung thẻ xuống; đệm 0.25rem 0.625rem, bo góc 1rem, 0.8125rem, 700, chữ trắng trên cam đất |

Mọi chữ nằm gọn trong thẻ của nó, ở màn hình 390 px và 1280 px; trang không cuộn ngang. Chữ trên mọi nền đạt tương phản từ 4,5 : 1.
