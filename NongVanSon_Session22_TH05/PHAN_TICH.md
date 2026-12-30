# Phân tích và thiết kế: sao kê BIDV

## 1. Input / Output

| Chức năng | Input | Output | Bẫy |
|---|---|---|---|
| 1 | 1 | Các dòng sao kê | Sổ rỗng không có dòng |
| 2 | Ngày, tiền nguyên, nội dung | Đã thêm mã ở vị trí i | Ngày phải có dạng YYYY-MM-DD; Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000; Nội dung phải có từ 1 đến 30 ký tự |
| 3 | Từ ngày, đến ngày | Giao dịch, số lượng, tiền vào và tiền ra | Ngày sai hoặc Khoảng ngày không hợp lệ: <từ> - <đến>; khoảng rỗng: Có 0 giao dịch, tiền vào 0đ, tiền ra 0đ |
| 4 | 4 | Bảng thời gian 200 truy vấn | Đo thật trên ba kích thước |
| 5 | 5 | Số giao dịch và lời chào | Thoát |

Lỗi dữ liệu có tiền tố Lỗi:. Thêm sai không đổi rows, dates hoặc next_no. Hàm check_date có sẵn chỉ kiểm tra định dạng và phạm vi tháng/ngày, không kiểm tra lịch thực tế.

## 2. Luồng chương trình

Khởi tạo sổ mẫu. Lặp in menu, đọc lựa chọn. Chọn 1 in sổ; chọn 2 đọc đủ ba trường, kiểm tra rồi chèn; chọn 3 kiểm tra hai ngày, tìm hai mốc, lấy lát cắt và tính tổng; chọn 4 đo; chọn 5 thoát. Bắt ValueError rồi quay lại menu. Menu sai báo lựa chọn không hợp lệ.

## 3. Chọn bisect_left / bisect_right

bisect_left tìm ngày đầu tiên >= start; bisect_right tìm vị trí đầu tiên > end. rows[i:j] gồm cả hai đầu ngày. Khi thêm dùng bisect_right để đứng sau các giao dịch cùng ngày.

| Khoảng (sổ mẫu ban đầu) | i | j | Số dòng |
|---|---:|---:|---:|
| 2026-12-01 đến 2026-12-05 | 0 | 6 | 6 |
| 2026-12-05 đến 2026-12-05 | 3 | 6 | 3 |
| 2026-12-06 đến 2026-12-07 | 6 | 6 | 0 |
| 2026-11-01 đến 2026-11-30 | 0 | 0 | 0 |
| Sổ rỗng | 0 | 0 | 0 |

Thêm ngày 2026-12-05 ở vị trí 6, mã GD0009.

## 4. List dates song song

dates chứa khóa ngày, cho phép bisect trực tiếp mà không tạo lại list khóa mỗi lần tra. Python cũng hỗ trợ bisect với key trên rows, nhưng dates đơn giản và đúng yêu cầu. Tốn O(n) bộ nhớ thêm; chèn hai list cùng vị trí, tìm vị trí O(log n), dời phần tử O(n).

## 5. Số đo và Big-O

Đo thực tế thuật toán benchmark đúng theo mã trên GitHub trong môi trường Linux x86_64, Python 3.13.5, 200 khoảng ngày chung cho hai phương pháp ở mỗi n, seed 20, timeit một lượt; không phải máy cá nhân sinh viên.

| n | duyệt cả sổ (ms) | bisect (ms) |
|---:|---:|---:|
| 20000 | 402.19 | 1.69 |
| 40000 | 811.52 | 1.06 |
| 80000 | 2271.97 | 0.60 |

period_scan O(n), bounds O(log n), period và summary O(log n + k) với k là số kết quả. Khi n gấp đôi, duyệt tăng khoảng hai lần hoặc hơn do dao động, bisect tăng ít hơn. Phép đo so sánh duyệt lấy kết quả với tìm hai mốc, chưa tính lát cắt của bisect. Chạy main.py chọn 4 để đo lại trên máy cá nhân; chạy kiem_tra.py để xác nhận bốn mục và giới hạn hai giây.

Kiểm tra riêng thuật toán bounds với 20.000 truy vấn trên 200.000 giao dịch: 0,108 giây trong môi trường đo. Chưa chạy toàn bộ kiem_tra.py trên bản GitHub.
