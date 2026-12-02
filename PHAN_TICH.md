# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Trường hợp bẫy |
|---|---|---|---|
| 1. Nhập tiền gửi và lãi suất | Tiền gửi, lãi suất năm | `Đã lưu: gửi <tiền>đ, lãi <tỷ lệ>%/năm.` | Tiền hoặc lãi sai: `Lỗi: <thông báo có sẵn>` |
| 2. Số dư sau n tháng | Tháng 1–600 | `Sau <n> tháng: <tiền>đ` | Chưa nhập ở chức năng 1; số tháng sai `Lỗi: Số tháng phải là số nguyên từ 1 đến 600` |
| 3. Số tháng đạt mục tiêu | Số tiền mục tiêu hợp lệ | `Cần <k> tháng để đạt <tiền>.` | Chưa nhập; mục tiêu đã đạt => 0 tháng; lãi 0 hoặc không tăng; vượt 600 tháng |
| 4. Bảng số dư cuối năm | Số năm 1–50 | Mỗi dòng `Năm <i>: <tiền>đ` | Chưa nhập; số năm sai `Lỗi: Số năm phải là số nguyên từ 1 đến 50` |
| 5. Thoát | Không nhập | `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | Không có |
| Menu sai | Chuỗi nhập | Gọi chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Chưa có dữ liệu gửi/lãi suất, chức năng 2–4 chỉ in thông báo yêu cầu chức năng 1.
2. Chức năng 1 kiểm tra tiền gửi và lãi suất, chỉ lưu cả hai khi cả hai hợp lệ.
3. Chức năng 2 đọc số tháng hợp lệ và tính số dư đệ quy.
4. Chức năng 3 đọc mục tiêu, kiểm tra mục tiêu đã đạt, không tăng và quá 600 tháng.
5. Chức năng 4 đọc số năm hợp lệ và in bảng số dư cuối từng năm.
6. Chức năng 5 kết thúc; lựa chọn sai được in và quay lại menu.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after` | `months == 0` trả tiền gốc | Tính số dư 1 tháng rồi gọi cho `months - 1` | Mỗi lời gọi giảm số tháng đến 0 |
| `months_to_reach` | Mục tiêu đã đạt tại số dư hiện tại | Tính số dư ở tháng kế tiếp; tăng biến đếm và gọi lại | Tiết kiệm chạm mục tiêu, số dư không tăng, hoặc chạm giới hạn 600 tháng |
| `yearly_table` | `years == 0` trả danh sách rỗng | Tính số dư sau 12 tháng rồi gọi với số dư mới và `years - 1` | Mỗi lời gọi giảm số năm đến 0 |

Trong `months_to_reach`, trường hợp không tăng được phát hiện ngay bằng hai số dư liên tiếp bằng nhau. Trường hợp lãi suất 0 hoặc lãi làm tròn xuống vẫn không tạo phần dư mới nên hàm trả lỗi thay vì gọi vô hạn.

## 4. Độ sâu đệ quy và giới hạn 600 tháng

`months_to_reach` gọi tối đa 601 tầng cho các trường hợp đếm từ tháng 0 đến tháng 600. Đây nhỏ hơn giới hạn đệ quy mặc định của Python khoảng 1.000 tầng.

Nếu sau 600 tháng vẫn chưa đạt mục tiêu, hàm báo `Cần hơn 600 tháng để đạt mục tiêu` thay vì tiếp tục đệ quy đến `RecursionError`. Với lãi không tăng, hàm dừng ngay trong bước kiểm tra hai số dư liên tiếp.
