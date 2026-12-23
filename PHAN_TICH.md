# Phân tích và thiết kế: xếp hạng cửa hàng Thế Giới Di Động

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xếp hạng theo tiêu chí | Chuỗi tiêu chí cách nhau bằng dấu phẩy | Bảng cửa hàng đã xếp | Tiêu chí không hợp lệ, Tiêu chí bị lặp, Cần ít nhất một tiêu chí |
| 2. Xem k cửa hàng dẫn đầu | Chuỗi tiêu chí và số k (chuỗi số) | k cửa hàng đứng đầu | Báo lỗi tiêu chí trước, sau đó mới báo Số cửa hàng phải từ 1 đến n |
| 3. Cập nhật số liệu cửa hàng | Mã, doanh thu mới, số đơn mới (chuỗi) | Đã cập nhật kèm mã | Báo Không có cửa hàng trước, sau đó mới kiểm tra doanh thu và số đơn từ 0 đến 100000 |
| 4. Đo bản cũ và bản mới | Không cần nhập | Bảng n, ms bản cũ, ms bản mới | Không có |
| 5. Thoát | Số 5 (chuỗi) | Tạm biệt! | Ngoài 1-5 báo Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình

1. Tạo danh sách cửa hàng mẫu và đối tượng Report.
2. Lặp hiển thị menu và dùng match case xử lý lựa chọn từ 1 đến 5.
3. Gọi phương thức tương ứng của Report; nếu gặp ValueError thì in Lỗi kèm thông báo rồi quay lại menu.
4. Chọn 5 để in Tạm biệt! và thoát.

## 3. Bản cũ: số phép so sánh, vì sao đúng, vì sao chậm

- Số phép so sánh: với c tiêu chí cộng thêm 1 tiêu chí mã tăng, bản cũ chạy c + 1 lượt Bubble sort, mỗi lượt khoảng n(n - 1)/2 phép so sánh nên tổng cộng (c + 1) * n * (n - 1) / 2 phép so sánh.
- Vì sao đúng: bản cũ duyệt ngược từ tiêu chí phụ lên tiêu chí chính, mỗi lượt dùng Bubble sort ổn định nên thứ tự của các tiêu chí phụ trước đó được giữ nguyên khi bằng nhau.
- Vì sao chậm: độ phức tạp là O(c * n^2), khi n tăng gấp đôi thì thời gian tăng khoảng 4 lần.

## 4. Thiết kế Report và Big-O

- Dựng khóa tuple cho mỗi cửa hàng theo danh sách tiêu chí đã nhập: trường giảm dần thì lấy số âm (-giá trị), trường tỉnh tăng giữ nguyên chuỗi, cuối tuple thêm mã cửa hàng để phá vỡ hòa giống bản cũ.
- Gọi sorted một lần trên bản chép [s[:] for s in self.stores] với hàm khóa vừa dựng.
- Độ phức tạp thời gian: O(n log n) cho mỗi lần xếp hạng, bộ nhớ O(n).
- Trả về bản chép từng dòng giúp việc sửa kết quả bên ngoài không làm thay đổi dữ liệu gốc trong Report.

## 5. Số đo

Python 3.15.2, MSI GF65

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 250 | 6.9 | 0.2 |
| 500 | 27.4 | 0.6 |
| 1000 | 114.1 | 0.7 |

Nhận xét: khi n tăng gấp đôi, bản cũ tăng xấp xỉ 4 lần (từ 6.9 ms lên 27.4 ms rồi 114.1 ms), còn bản mới chỉ tăng nhẹ và vẫn dưới 1 ms.

## 6. Nghiên cứu mở rộng: key và cmp_to_key

- Tham số key hoạt động theo kiểu decorate - sort - undecorate: Python chỉ gọi hàm khóa đúng 1 lần cho mỗi phần tử để tính khóa trước khi sắp xếp.
- functools.cmp_to_key phải gọi hàm so sánh ở mỗi phép so sánh giữa hai phần tử trong quá trình sắp xếp nên số lần gọi lớn hơn rất nhiều.
- Kết quả chạy nghien_cuu.py trên 10000 cửa hàng:
  - key= : 10000 lần gọi, 7.6 ms
  - cmp_to_key : 118979 lần gọi, 40.7 ms

Nguồn đã đọc:
1. Google AI
