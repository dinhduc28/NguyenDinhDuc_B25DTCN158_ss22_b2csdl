
# PHÂN TÍCH - TÂM ANH VISIT LOOKUP CLI

## 1. Phân tích bài toán

Bệnh viện Tâm Anh có lịch khám được sắp xếp theo hai tiêu chí:

1. Mã bác sĩ tăng dần.
2. Trong cùng một bác sĩ, giờ khám tăng dần.

Mỗi lượt khám được lưu bằng tuple:

(doctor_code, time, patient_code)

Ví dụ:

("BS104", "08:30", "BN2002")

Vì lịch đã được sắp xếp nên có thể sử dụng tìm kiếm nhị phân để tìm nhanh các lượt khám của một bác sĩ.

## 2. Input và Output

### Chức năng 1: Xem lịch khám

Input:
- Không có dữ liệu nhập.

Output:
- Hiển thị tất cả lượt khám.
- Mỗi lượt có vị trí bắt đầu từ 0.
- Hiển thị mã bác sĩ, giờ khám và mã bệnh nhân.

Ví dụ:

0. BS101 | 08:00 | BN2001
1. BS101 | 09:30 | BN2005
2. BS104 | 08:30 | BN2002

### Chức năng 2: Tra lượt khám của bác sĩ

Input:
- Mã bác sĩ dạng BS và 3 chữ số.

Output:
- Hiển thị tất cả lượt khám của bác sĩ.
- Hiển thị số lượt khám và vị trí đầu, cuối.

Ví dụ:

BS104: 3 lượt khám, từ vị trí 2 đến 4

Nếu không có lượt khám:

BS105: chưa có lượt khám (vị trí chèn 5)

Các trường hợp cần kiểm tra:

- BS101: bác sĩ ở đầu lịch.
- BS112: bác sĩ ở cuối lịch.
- BS104: bác sĩ có nhiều lượt liên tiếp.
- BS105: bác sĩ nằm giữa nhưng chưa có lịch.
- BS100: mã nhỏ hơn tất cả mã hiện tại.
- BS120: mã lớn hơn tất cả mã hiện tại.
- Lịch rỗng: vị trí chèn bằng 0.

Nếu mã bác sĩ sai thì thông báo lỗi và không thực hiện tìm kiếm.

### Chức năng 3: Thêm lượt khám

Input:
- Mã bác sĩ.
- Giờ khám từ 07:00 đến 17:00.
- Mã bệnh nhân.

Output:
- Nếu dữ liệu hợp lệ và không trùng giờ: thêm lượt khám đúng vị trí.
- Nếu dữ liệu sai: thông báo lỗi.
- Nếu bác sĩ đã có lịch đúng giờ đó: không thêm.

Ví dụ:

Đã thêm BS104 lúc 09:00 ở vị trí 3

Các trường hợp cần kiểm tra:

- Thêm giờ sớm nhất trong nhóm.
- Thêm giờ muộn nhất trong nhóm.
- Thêm giờ nằm giữa hai lượt.
- Thêm bác sĩ chưa có lịch.
- Thêm giờ đã tồn tại.
- Mã bác sĩ sai.
- Mã bệnh nhân sai.
- Giờ khám sai.

### Chức năng 4: Thoát

Input:
- Người dùng chọn 4.

Output:

Lịch có 8 lượt khám. Tạm biệt!

Nếu đã thêm một lượt thành công thì số lượt được cập nhật.

## 3. Thiết kế thuật toán

### 3.1. Hàm first_position()

Mục đích:

Tìm vị trí đầu tiên có mã bác sĩ lớn hơn hoặc bằng mã cần tìm.

Sử dụng hai biến:

- left: vị trí đầu đoạn tìm kiếm.
- right: vị trí cuối đoạn tìm kiếm, không bao gồm right.

Các bước:

1. Khởi tạo left = 0.
2. Khởi tạo right = len(visits).
3. Tính mid = (left + right) // 2.
4. Nếu mã bác sĩ tại mid >= mã cần tìm thì thu hẹp right = mid.
5. Ngược lại, cập nhật left = mid + 1.
6. Lặp đến khi left >= right.
7. Trả về left.

Code:

```python
if visits[mid][0] >= doctor_code:
    right = mid
else:
    left = mid + 1
```

### 3.2. Hàm after_last()

Mục đích:

Tìm vị trí đầu tiên có mã bác sĩ lớn hơn mã cần tìm.

Các bước thực hiện giống first_position():

1. Khởi tạo left = 0.
2. Khởi tạo right = len(visits).
3. Tính mid.
4. Nếu mã bác sĩ tại mid > mã cần tìm thì cập nhật right = mid.
5. Ngược lại, cập nhật left = mid + 1.
6. Lặp đến khi left >= right.
7. Trả về left.

Code:

```python
if visits[mid][0] > doctor_code:
    right = mid
else:
    left = mid + 1
```

Điểm khác nhau duy nhất giữa hai thuật toán:

- first_position sử dụng >=.
- after_last sử dụng >.

Dấu >= giúp tìm vị trí đầu tiên của nhóm.

Dấu > giúp tìm vị trí ngay sau phần tử cuối cùng của nhóm.

### 3.3. Chạy tay với BS104

Dữ liệu:

| Vị trí | Mã bác sĩ |
|---|---|
| 0 | BS101 |
| 1 | BS101 |
| 2 | BS104 |
| 3 | BS104 |
| 4 | BS104 |
| 5 | BS108 |
| 6 | BS112 |
| 7 | BS112 |

Tìm vị trí đầu tiên của BS104:

| Lần | left | right | mid | Mã tại mid | Kết quả |
|---|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | right = 4 |
| 2 | 0 | 4 | 2 | BS104 | right = 2 |
| 3 | 0 | 2 | 1 | BS101 | left = 2 |

Kết quả: first_position = 2.

Tìm vị trí ngay sau lượt cuối của BS104:

| Lần | left | right | mid | Mã tại mid | Kết quả |
|---|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | left = 5 |
| 2 | 5 | 8 | 6 | BS112 | right = 6 |
| 3 | 5 | 6 | 5 | BS108 | right = 5 |

Kết quả: after_last = 5.

Số lượt khám:

5 - 2 = 3 lượt.

Vị trí các lượt khám: 2, 3, 4.

### 3.4. Chạy tay với BS105

BS105 chưa xuất hiện trong lịch.

Tìm vị trí đầu tiên:

| Lần | left | right | mid | Mã tại mid | Kết quả |
|---|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | left = 5 |
| 2 | 5 | 8 | 6 | BS112 | right = 6 |
| 3 | 5 | 6 | 5 | BS108 | right = 5 |

Kết quả: first_position = 5.

Tìm vị trí ngay sau:

| Lần | left | right | mid | Mã tại mid | Kết quả |
|---|---:|---:|---:|---|---|
| 1 | 0 | 8 | 4 | BS104 | left = 5 |
| 2 | 5 | 8 | 6 | BS112 | right = 6 |
| 3 | 5 | 6 | 5 | BS108 | right = 5 |

Kết quả: after_last = 5.

Số lượt khám:

5 - 5 = 0.

Thông báo:

BS105: chưa có lượt khám (vị trí chèn 5)

## 4. Vì sao không dùng cách gặp là dừng?

Cách cũ:

1. Duyệt danh sách tìm một lượt của bác sĩ.
2. Khi gặp thì dừng.
3. Đi ngược và đi xuôi để tìm những lượt còn lại.

Nhược điểm:

- Có thể phải duyệt nhiều phần tử trước khi gặp bác sĩ.
- Có thể bỏ sót lượt đầu nếu xử lý vị trí bắt đầu không đúng.
- Phải tiếp tục duyệt để tìm các lượt còn lại.
- Khi bác sĩ có nhiều lượt khám, thời gian xử lý tăng lên.

So sánh độ phức tạp:

| Phương pháp | Độ phức tạp |
|---|---|
| Duyệt tuần tự | O(n) |
| Tìm bằng hai lần nhị phân | O(log n) |

Trong đó:
- n là tổng số lượt khám.
- k là số lượt khám của một bác sĩ.

Hai lần tìm kiếm nhị phân có độ phức tạp O(log n).

Sau khi tìm được hai vị trí, nếu cần hiển thị tất cả lượt khám thì mất thêm O(k).

Tổng thời gian tra cứu và hiển thị là:

O(log n + k).

## 5. Thuật toán thêm lượt khám

Hàm add_visit() thực hiện các bước:

Bước 1: Chuẩn hóa mã bác sĩ và mã bệnh nhân thành chữ in hoa.

Bước 2: Kiểm tra mã bác sĩ.

Bước 3: Kiểm tra giờ khám.

Bước 4: Kiểm tra mã bệnh nhân.

Bước 5: Gọi first_position() để tìm vị trí đầu nhóm bác sĩ.

Bước 6: Gọi after_last() để tìm vị trí ngay sau nhóm bác sĩ.

Bước 7: Chỉ tìm kiếm trong đoạn của bác sĩ để tìm vị trí giờ khám.

Nếu giờ tại mid nhỏ hơn giờ mới thì tìm bên phải.

Ngược lại thì tìm bên trái.

Bước 8: Kiểm tra giờ có bị trùng không.

Bước 9: Nếu không trùng thì sử dụng insert() để thêm lượt khám.

Ví dụ:

Lịch của BS104:

08:30
10:00
14:00

Thêm lượt mới lúc 09:00.

Vị trí chèn là 3.

Lịch mới:

08:30
09:00
10:00
14:00

Nếu thêm một bác sĩ chưa có lịch, vị trí chèn là vị trí tìm được bằng first_position().

### Độ phức tạp khi thêm

- Tìm đầu nhóm: O(log n).
- Tìm cuối nhóm: O(log n).
- Tìm vị trí theo giờ: O(log k).
- Chèn vào list Python: O(n) trong trường hợp xấu nhất do phải dịch chuyển phần tử.

Tổng thời gian:

O(n).

Phần tìm kiếm vị trí chèn có độ phức tạp:

O(log n + log k).

## 6. Luồng chương trình

1. Khởi tạo lịch bằng make_visits().
2. Hiển thị menu.
3. Nhận lựa chọn của người dùng.
4. Nếu chọn 1: hiển thị toàn bộ lịch.
5. Nếu chọn 2: nhập mã bác sĩ, tìm kiếm và hiển thị kết quả.
6. Nếu chọn 3: nhập dữ liệu, kiểm tra và thêm lượt khám.
7. Nếu chọn 4: hiển thị tổng số lượt khám và kết thúc.
8. Nếu nhập sai: thông báo lỗi và quay lại menu.

Sơ đồ luồng:

```text
       Bắt đầu
           |
     Khởi tạo lịch
           |
       Hiện menu
           |
      Nhập lựa chọn
           |
    +------+------+
    |      |      |
    1      2      3
    |      |      |
  Xem    Tra cứu  Thêm
  lịch   bác sĩ   lượt
    |      |      |
    +------+------+
           |
       Quay lại
        menu
           |
     Chọn chức năng 4
           |
      Hiện tổng lượt
           |
        Kết thúc
```

## 7. Kết luận

Bài làm sử dụng hai lần tìm kiếm nhị phân để xác định chính xác đoạn lịch của một bác sĩ.

Ưu điểm:

- Không cần duyệt toàn bộ danh sách khi tra cứu.
- Không bỏ sót lượt đầu hoặc lượt cuối.
- Xử lý được bác sĩ chưa có lịch.
- Thêm lượt khám đúng vị trí theo giờ.
- Kiểm tra dữ liệu sai và giờ bị trùng.
- Không sử dụng thư viện bisect.

Độ phức tạp tra cứu: O(log n) nếu chỉ lấy hai vị trí, O(log n + k) nếu hiển thị tất cả lượt khám.

Độ phức tạp thêm: O(n) do thao tác chèn vào list Python.
