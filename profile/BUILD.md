# Chỉnh sửa hồ sơ @belongkawaii

`README.md`, `index.html` và các tệp trong `profile/cards/` được tạo từ `profile/render.py`. Giữ nguyên các đường dẫn này khi đưa lên repo [belongkawaii/belongkawaii](https://github.com/belongkawaii/belongkawaii).

## Chạy trên máy

Từ thư mục gốc của repo, dùng Python 3.10 trở lên. Các lệnh bên dưới chỉ cần thư viện chuẩn.

```powershell
# Dựng lại hồ sơ từ dữ liệu đã lưu
python -B profile/render.py

# Lấy số liệu GitHub mới và dựng lại hồ sơ
python -B profile/render.py --refresh

# Xuất thêm một bản HTML chứa cả hình ảnh, có thể mở độc lập
python -B profile/render.py --standalone ../belongkawaii-preview.html
```

- Đổi ảnh bằng cách thay `profile/assets/itsuki.gif`. Hàm `portrait()` trong `render.py` đặt GIF vào khung ảnh. Khi đổi tỉ lệ ảnh, chỉnh tọa độ và kích thước thẻ `image` trong hàm này.
- Để chỉnh giao diện bưu thiếp hồng đỏ, mở `profile/theme.py`. Bảng màu ở đầu tệp, các dải màu và hoa văn nằm trong `DEFS`. Hàm `header()` trong `profile/render.py` sắp xếp ảnh, chữ và họa tiết trên bìa.
- Sửa giới thiệu và lịch sử trong `bio()`. Sửa danh sách công nghệ ở `STACK`, các dự án ở `PROJECTS` và liên hệ ở `contacts()`.
- `shopmee()` và `details()` mô tả [Shopmee](https://github.com/belongkawaii/Shopmee) và [quy trình đặt hàng](https://github.com/belongkawaii/Shopmee/blob/main/app/Services/OrderService.php).
- Các tệp có đuôi `-sm.svg` dành cho màn hình rộng tối đa 600 px. Phông chữ, biểu tượng và ảnh nằm trong từng SVG nên GitHub có thể tải trực tiếp.

## Hiệu ứng

Trên GitHub, các thẻ tự chạy hiệu ứng khi ảnh SVG được tải. Sửa thời lượng và chuyển động trong `profile/motion.css`, sau đó chạy lại lệnh dựng hồ sơ. Các hàm `motion()`, `reveal()` và `wipe()` trong `profile/theme.py` áp dụng hiệu ứng lên từng phần của thẻ. Các liên kết có mô tả ngắn trong thuộc tính `title`.

Mở `index.html` trong trình duyệt để xem thẻ nổi và ánh sáng di chuyển theo chuột. Cuộn xuống để xem từng hàng xuất hiện. Dùng phím Tab để chuyển giữa các liên kết. Chỉnh giao diện này trong `profile/page.html`. Các chuyển động CSS mới tôn trọng tùy chọn giảm chuyển động của hệ điều hành. GIF Itsuki vẫn phát như bản gốc.

[GitHub lọc mã HTML trong README](https://github.com/github/markup#the-biography-of-a-readme). [SVG được nhúng dưới dạng ảnh](https://www.w3.org/TR/SVG2/conform.html#processing-modes) có thể chạy hoạt ảnh nhưng không nhận sự kiện con trỏ bên trong ảnh. Vì vậy, hiệu ứng rê chuột tùy chỉnh chỉ có trong bản HTML.

## Cập nhật thống kê

Workflow `Refresh profile` chạy hằng ngày lúc 08:17 giờ Việt Nam khi GitHub Actions được bật và cho phép ghi vào nhánh mặc định. Có thể chạy thủ công trong **Actions → Refresh profile → Run workflow**. Workflow dùng `GITHUB_TOKEN` do GitHub cung cấp.

Số commit, pull request và issue đến từ GitHub Search theo tác giả. Tổng sao và số repo chỉ tính repo công khai do tài khoản sở hữu, bỏ qua fork. Tỉ lệ ngôn ngữ tính theo số byte GitHub báo cáo, bỏ qua repo hồ sơ. Lịch lấy từ [biểu đồ đóng góp công khai](https://github.com/users/belongkawaii/contributions), gồm cả những ngày đầu tuần đầu tiên mà GitHub hiển thị. Số ngày liên tiếp là chuỗi dài nhất trong bảng.

Nếu GitHub thay đổi cấu trúc lịch hoặc tạm giới hạn API, workflow dừng trước khi commit. Hồ sơ vẫn dùng lần cập nhật thành công gần nhất. Nội dung dự án và lịch sử trong `bio()` được cập nhật thủ công.

## Tài nguyên

- Bố cục lấy cảm hứng từ [tinhvn26](https://github.com/tinhvn26). Mã tạo thẻ được viết riêng cho hồ sơ này.
- GIF Itsuki Nakano do chủ hồ sơ cung cấp.
- [Nunito](https://github.com/googlefonts/nunito) và [Pacifico](https://github.com/googlefonts/Pacifico) qua Fontsource, giấy phép [Nunito](assets/nunito-OFL.txt) và [Pacifico](assets/pacifico-OFL.txt).
- [Simple Icons 13.21.0](https://github.com/simple-icons/simple-icons/tree/13.21.0), giấy phép [CC0](assets/CC0.md). Các nhãn hiệu thuộc về chủ sở hữu tương ứng.
