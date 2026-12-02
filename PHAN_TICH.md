# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| 1. Xem toàn bộ lô | Chọn `1` | In mỗi voucher và `Tổng: <n> voucher, giá trị <tổng>k` | Lô rỗng: `Lô voucher đang trống.` |
| 1. Xem gần nhất | Chọn `2`, nhập `k` | In tối đa `k` voucher, mới nhất trước | `k` sai: `Lỗi: Số voucher phải là số nguyên dương` |
| 2. Phát voucher | Mã và giá trị (nghìn đồng) | Chuẩn hóa mã in hoa, nối voucher vào cuối lô; mã trùng vẫn được chấp nhận | Mã sai: `Lỗi: Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ`; giá trị sai: `Lỗi: Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)`; lô không đổi khi lỗi |
| 3. Tìm mã trùng | Chọn giải pháp `1` hoặc `2` | In mỗi mã trùng một lần, số lần, theo thứ tự mã tăng dần | Lô rỗng, một voucher, không trùng: `Không có mã trùng.`; hai hàm không sửa lô |
| 4. Đo hiệu năng | Chọn `4` | Thời gian hai thuật toán với 1k, 2k, 4k voucher | Thời gian thay đổi theo máy và tải hệ thống |
| 5. Thoát | Chọn `5` | `Đã khóa lô voucher. Tạm biệt!` | — |
| Menu chính / phụ | Chọn mục | Chức năng tương ứng | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; menu phụ sai: `Lựa chọn không hợp lệ.` |

`issue` kiểm tra dữ liệu trước khi thêm. `make_vouchers()` sao chép từng voucher nên các thao tác trên lô hiện tại không ảnh hưởng dữ liệu mẫu.

## 2. Luồng chương trình

1. Tạo lô voucher mẫu.
2. Lặp menu chính đến khi người dùng thoát.
3. Với phát voucher, bỏ khoảng trắng, chuẩn hóa mã thành chữ hoa, kiểm tra mã và giá trị; chỉ sau khi hợp lệ mới thêm vào cuối lô.
4. Với tìm trùng, gọi một trong hai hàm nghiệp vụ. Cả hai trả list các cặp `(mã, số lần)` đã sắp tăng theo mã; menu chỉ định dạng và in kết quả.
5. Với xem gần nhất, lấy tối đa `k` phần tử cuối và in ngược thứ tự; không đảo hoặc sửa lô gốc.

## 3. Hai giải pháp tìm mã trùng

Lô mẫu theo thứ tự phát:

```text
LZ8K2Q1A, LZ3M9P0B, LZ8K2Q1A, LZ7T4R2C,
LZ3M9P0B, LZ1X5W6D, LZ8K2Q1A
```

Kết quả của cả hai giải pháp:

```text
LZ3M9P0B (2 lần), LZ8K2Q1A (3 lần)
```

### Giải pháp 1: dò list

Đi qua các mã, bỏ qua mã đã xét, rồi với mỗi mã chưa xét đếm số lần xuất hiện bằng cách dò toàn bộ lô. Chỉ giữ mã có số lần lớn hơn một, cuối cùng sắp kết quả theo mã.

```text
đã_xét = []
mã_trùng = []
cho từng voucher:
    nếu mã đã nằm trong đã_xét: bỏ qua
    thêm mã vào đã_xét
    đếm số lần mã xuất hiện bằng một vòng lặp toàn lô
    nếu số lần > 1: thêm (mã, số lần)
sắp mã_trùng theo mã
```

Ưu điểm là cách làm trực tiếp, chỉ dùng list. Nhược điểm là nhiều vòng lặp lồng nhau khiến thời gian bậc hai.

### Giải pháp 2: sắp xếp rồi quét nhóm liên tiếp

Tạo list mã riêng, sắp xếp list đó, rồi quét một lần để đếm từng nhóm mã liền nhau. Không dùng `dict`, `set` hay `collections`, và không đổi thứ tự lô đầu vào.

```text
mã_đã_sắp_xếp = sắp xếp các mã trong list mới
quét từ trái sang phải:
    đếm độ dài nhóm các mã giống nhau liên tiếp
    nếu độ dài > 1: thêm (mã, độ dài) vào kết quả
```

Với lô mẫu, list mã sau sắp xếp có dạng:

```text
LZ1X5W6D, LZ3M9P0B, LZ3M9P0B, LZ7T4R2C,
LZ8K2Q1A, LZ8K2Q1A, LZ8K2Q1A
```

## 4. So sánh

| Tiêu chí | Giải pháp 1: dò list | Giải pháp 2: sort + quét |
|---|---|---|
| Tốc độ | `O(n²)`; 4.000 voucher đo được khoảng 329,276 ms | `O(n log n)`; 4.000 voucher đo được khoảng 0,417 ms |
| Bộ nhớ phụ | `O(u + d)` cho list mã đã xét và kết quả, với `u` mã khác nhau, `d` mã trùng | `O(n)` cho list mã được sắp xếp và kết quả |
| Độ dễ đọc | Ý tưởng đếm từng mã dễ hình dung, nhưng cần tránh đếm lặp | Luồng sort rồi quét nhóm ngắn gọn, cần hiểu thứ tự sắp xếp |
| Dễ bảo trì | Cấu trúc đơn giản nhưng chậm khi dữ liệu tăng | Mỗi bước rõ ràng; có thể mở rộng để xử lý dữ liệu lớn |
| Phù hợp lô 200.000 mã | Không phù hợp do bậc hai | Phù hợp; thời gian thực tế phụ thuộc máy nhưng tăng gần `n log n` |

Đo bằng Python 3.14; một lần chạy cho mỗi thuật toán và cỡ dữ liệu. Số đo có thể dao động theo máy.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 1.000 | 20,705 | 0,120 |
| 2.000 | 85,689 (x4,1) | 0,223 (x1,9) |
| 4.000 | 329,276 (x3,8) | 0,417 (x1,9) |

Chọn giải pháp 2 cho lô 200.000 voucher: thao tác sắp xếp và quét nhóm không dùng cấu trúc cấm, không đổi dữ liệu đầu vào, và có tốc độ phù hợp hơn rõ rệt. Giải pháp 1 được giữ làm đối chứng để so sánh.
