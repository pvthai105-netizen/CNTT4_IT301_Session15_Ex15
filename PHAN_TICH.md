# Phản biện mã do AI viết: xếp đánh giá

## 1. Bộ dữ liệu thử

| STT | Dữ liệu | Kết quả đúng (dự đoán trước) | Kết quả mã AI | Lỗi nào lộ ra | Sau khi sửa |
|---|---|---|---|---|---|
| 1 | `[("A",3),("B",5)]` | `[("B",5),("A",3)]` | `[("A",3),("B",5)]` | Lỗi 1 | Đúng |
| 2 | `[("A",5),("B",3),("C",4)]` | `[("A",5),("C",4),("B",3)]` | `[("A",5),("C",4),("B",3)]` | Không có | Đúng |
| 3 | `[("A",5),("B",3),("C",3)]` | `[("A",5),("B",3),("C",3)]` | `[("A",5),("C",3),("B",3)]` | Lỗi 2 | Đúng |
| 4 | `[("A",3),("B",4),("C",5)]` | `[("C",5),("B",4),("A",3)]` | `[("A",3),("C",5),("B",4)]` | Lỗi 1 | Đúng |
| 5 | `[("A",5),("B",3),("C",4),("D",4)]` | `[("A",5),("C",4),("D",4),("B",3)]` | `[("A",5),("D",4),("C",4),("B",3)]` | Lỗi 2 | Đúng |
| 6 | `[("A",3),("B",4),("C",5)]` | `[("C",5),("B",4),("A",3)]` | List gốc cũng bị thay đổi | Lỗi 3 | List gốc giữ nguyên |

## 2. Phân tích từng lỗi

### Lỗi 1: `j > 0`

- Nguyên nhân: Không cho phép so sánh phần tử ở vị trí đầu tiên.
- Sửa thành `j >= 0`.

Bảng chạy tay với `[("A",3),("B",5)]`:

| i | j | So sánh | Kết quả |
|---|---|---|---|
| 1 | 0 | `0 > 0` sai | Không dịch chuyển |

### Lỗi 2: `<=`

- Nguyên nhân: Khi hai đánh giá bằng sao, phần tử gửi trước vẫn bị dịch sang phải, làm mất tính ổn định.
- Sửa thành `<`.

Bảng chạy tay với `[("A",5),("B",3),("C",3)]`:

| i | j | So sánh | Kết quả |
|---|---|---|---|
| 1 | 0 | `5 <= 3` sai | Không đổi |
| 2 | 1 | `3 <= 3` đúng | Đổi B và C |
| 2 | 0 | `j > 0` sai | Dừng |

### Lỗi 3: `result = reviews`

- Nguyên nhân: Hai biến cùng tham chiếu một list. Khi sắp xếp, list gốc cũng bị thay đổi.
- Sửa thành `result = reviews.copy()` để tạo list mới.

## 3. Đánh giá lời giải thích của AI

- Insertion Sort hiệu quả với dữ liệu gần sắp xếp: **Đúng**, tốt nhất O(n).
- Điều kiện `<=` giữ thứ tự đánh giá cùng sao: **Sai**, phải dùng `<`.
- Hàm trả về list mới: **Sai**, vì `result = reviews` không tạo list mới.
- Ba test đã bao phủ mọi trường hợp: **Sai**, chưa kiểm tra các trường hợp chèn lên đầu, đánh giá cùng sao và thay đổi list gốc.

Ba test đều xanh vì dữ liệu kiểm thử chưa làm xuất hiện các lỗi trên.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần mã | Giữ / Sửa / Bỏ | Lý do |
|---|---|---|
| `for i in range(1, len(result))` | Giữ | Duyệt các phần tử cần chèn. |
| `current = result[i]` | Giữ | Lưu phần tử hiện tại. |
| `j > 0` | Sửa | Thành `j >= 0` để kiểm tra phần tử đầu. |
| `<=` | Sửa | Thành `<` để giữ thứ tự cùng sao. |
| `result = reviews` | Sửa | Thành `reviews.copy()` để không thay đổi list gốc. |
| `return result` | Giữ | Trả về danh sách kết quả. |

## 5. Giải pháp thứ hai

Sử dụng Bubble Sort:

- So sánh hai phần tử liền kề.
- Nếu số sao bên trái thấp hơn bên phải thì đổi chỗ.
- Dùng `swapped` để dừng sớm khi không còn lần đổi chỗ nào.
- Chỉ đổi chỗ khi số sao khác nhau nên vẫn giữ thứ tự đánh giá cùng sao.

## 6. So sánh hai giải pháp

| Tiêu chí | Insertion (đã sửa) | Bubble Sort |
|---|---|---|
| Thời gian (Big-O) | Tốt nhất O(n), xấu nhất O(n²) | Tốt nhất O(n), xấu nhất O(n²) |
| Bộ nhớ phụ | O(n) do copy list | O(n) do copy list |
| Đo 10.000 đánh giá | 	1,775 giây | 3,894 giây |
| Dễ đọc, bảo trì | Dễ hiểu, thao tác chèn | Dễ hiểu, thao tác đổi chỗ |
| Phù hợp bối cảnh | Tốt khi dữ liệu gần sắp xếp | Có thể dừng sớm nhưng nhiều lần đổi chỗ |

**Lựa chọn và lý do:**

Tôi chọn Insertion Sort làm giải pháp chính vì thuật toán hoạt động tốt với dữ liệu gần sắp xếp và ít thao tác đổi chỗ hơn Bubble Sort. Bubble Sort được sử dụng làm giải pháp thứ hai để so sánh hai cách tiếp cận.