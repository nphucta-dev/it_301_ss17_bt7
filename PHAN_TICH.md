# Bài 7 – Chèn món mới vào bảng Flash Sale của Lazada

Các chỉ số bắt đầu từ 0. Ba lượt chạy tay dưới đây dùng mã cũ và theo đúng thứ tự trong đoạn chạy thử.

## 1. Thêm 89

Sau khi thêm tạm, bảng là `[49, 79, 99, 99, 149, 89]`. Biến `j = 6 - 2 = 4` trỏ tới món cuối của bảng cũ.

| j | So sánh giá | Thao tác |
|---|---|---|
| 4 | 149 ≥ 89 đúng | Chép 149 từ ô 4 sang ô 5 |
| 3 | 99 ≥ 89 đúng | Chép 99 từ ô 3 sang ô 4 |
| 2 | 99 ≥ 89 đúng | Chép 99 từ ô 2 sang ô 3 |
| 1 | 79 ≥ 89 sai | Dừng dịch |

Hàm đặt 89 vào ô `j + 1 = 2`. Bảng là `[49, 79, 89, 99, 99, 149]` nhưng hàm trả về 1, khiến giao diện tô sáng món 79.

## 2. Thêm 99 khi đã có hai món cùng giá

Gọi hai món cũ là A và B, món mới là C. Mã cũ dịch 149 từ ô 5 sang 6, B từ 4 sang 5 và A từ 3 sang 4 vì điều kiện `board[j] >= price` đúng cả khi hai giá bằng nhau. Vòng lặp dừng ở ô 2 vì 89 < 99.

Hàm đặt C vào ô 3, tạo thứ tự C, A, B và trả về 2. Đúng ra chỉ cần dịch 149 rồi dừng ở B. Dùng `board[j] > price` sẽ giữ thứ tự A, B, C và đặt C vào ô 5.

## 3. Thêm 29

Bảng trước khi chèn là `[49, 79, 89, 99, 99, 99, 149]`. Mã cũ dịch các ô 6, 5, 4, 3, 2, 1 sang phải một ô. Khi j về 0, điều kiện `j > 0` sai nên chương trình bỏ qua phép so sánh 49 với 29.

Hàm ghi 29 vào ô 1, cho ra `[49, 29, 79, 89, 99, 99, 99, 149]`. Giá trị trả về 0 tình cờ trùng vị trí mong đợi dù món nằm sai ô. Sau khi sửa, hàm dịch cả 49 sang ô 1, giảm j xuống −1 rồi ghi 29 vào ô 0.

## 4. Ba lỗi độc lập và dữ liệu nhỏ nhất

| Lỗi | Dữ liệu trước khi chèn | Biểu hiện và cách sửa |
|---|---|---|
| Bỏ qua ô 0 | `[49]`, thêm 29 | Kết quả là `[49, 29]`. Dùng `j >= 0` để xét cả 49. |
| Dịch cả giá bằng nhau | `[49, 99]`, thêm 99 | Món mới chiếm ô 1 của món cũ. Đổi `>=` thành `>` khi so giá để món mới vào ô 2. |
| Trả về sai chỉ số | `[]`, thêm 59 | Sau khi thêm tạm, j = 1 − 2 = −1. Vòng lặp không chạy. Hàm ghi vào ô 0 nhưng `return j` trả −1. Sửa thành `return j + 1`. |

Với mã cũ, bảng chỉ có một món 99 sẽ bỏ qua ô 0 nên chưa làm lộ lỗi dịch giá bằng nhau. Nếu đã sửa điều kiện biên, chỉ cần `[99]` và thêm 99 là đủ để phát hiện lỗi này.

## 5. Số phép so sánh

Gọi n là số món trước khi chèn. Chỉ đếm phép so sánh giá, không tính kiểm tra chỉ số. Nếu dịch k món, hàm so sánh k + 1 lần khi k < n và n lần khi k = n. Khi j âm, Python dừng ở điều kiện biên nên không đọc thêm giá nào.

- Bảng rỗng cần 0 phép so sánh giá.
- Với n ≥ 1, ít nhất 1 lần khi giá mới lớn hơn hoặc bằng giá cuối. Không cần dịch món nào.
- Nhiều nhất n lần khi món mới rẻ hơn tất cả hoặc khi cần dịch n − 1 món rồi dừng ở ô 0. Thời gian xấu nhất là O(n), bộ nhớ phụ O(1).

Nếu thêm vào cuối rồi chạy lại Insertion sort chuẩn từ ô 1, mỗi món từ ô 1 đến ô n − 1 của phần đã xếp vẫn phải so với món liền trước một lần. Lượt cuối giống hệt cách chèn trực tiếp. Với n ≥ 1, chạy lại toàn bảng cần từ n đến 2n − 1 phép so sánh giá. Chèn một lượt tiết kiệm đúng n − 1 phép so sánh và tránh ghi lại các món đã đúng chỗ.

## 6. Kết quả chạy sau khi sửa

Mỗi dòng ghi bảng sau khi chèn và chỉ số trả về. Năm ca kiểm thử được viết theo đề. Ca trùng giá còn kiểm tra danh tính của từng món để xác nhận thứ tự đăng.

| Ca | Bảng đầu | Giá | Mong đợi | Thực tế |
|---|---|---:|---|---|
| Trống | [] | 59 | [59], ô 0 | [59], ô 0 |
| Rẻ nhất | [49, 79, 89, 99, 99, 99, 149] | 29 | [29, 49, 79, 89, 99, 99, 99, 149], ô 0 | [29, 49, 79, 89, 99, 99, 99, 149], ô 0 |
| Đắt nhất | [29, 49, 79, 89, 99, 99, 99, 149] | 199 | [29, 49, 79, 89, 99, 99, 99, 149, 199], ô 8 | [29, 49, 79, 89, 99, 99, 99, 149, 199], ô 8 |
| Trùng | [49, 79, 89, 99, 99, 149] | 99 | [49, 79, 89, 99, 99, 99, 149], ô 5 | [49, 79, 89, 99, 99, 99, 149], ô 5 |
| Ở giữa | [49, 79, 99, 99, 149] | 89 | [49, 79, 89, 99, 99, 149], ô 2 | [49, 79, 89, 99, 99, 149], ô 2 |

Lệnh `pytest -q` cho kết quả **5 passed**. Lệnh `python flash_sale.py` in ra đúng năm dòng sau.

```text
Thêm  89 -> vị trí 2: [49, 79, 89, 99, 99, 149]
Thêm  99 -> vị trí 5: [49, 79, 89, 99, 99, 99, 149]
Thêm  29 -> vị trí 0: [29, 49, 79, 89, 99, 99, 99, 149]
Thêm 199 -> vị trí 8: [29, 49, 79, 89, 99, 99, 99, 149, 199]
Bảng trống, thêm 59 -> vị trí 0 [59]
```
