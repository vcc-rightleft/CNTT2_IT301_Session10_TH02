Phân tích và thiết kế: tổng đài Mobifone
1. Input / Output
Chức năng	Dữ liệu nhập (kiểu)	Kết quả in ra khi hợp lệ	Thông báo trong các bẫy
Xem hàng chờ	1 (str)	Danh sách cuộc gọi và số lượng	Đang chờ: 0 cuộc gọi
Cuộc gọi đến	Số điện thoại (str)	Mã cuộc gọi, số điện thoại, vị trí	Số không hợp lệ hoặc đang trong hàng chờ
Nhận cuộc gọi	3 (str)	Đang nghe CG001 (0901234567).	Không có cuộc gọi đang chờ
Xem tiếp theo	4 (str)	Thông tin cuộc gọi đầu hàng	Không có cuộc gọi đang chờ
Thoát	5 (str)	Thông báo kết thúc	Không
Menu sai	Chuỗi bất kỳ	Không	Lựa chọn không hợp lệ

2. Luồng chương trình
Bắt đầu → Tạo hàng chờ mẫu → Hiển thị menu → Nhập lựa chọn.
- Chọn 1: Hiển thị hàng chờ và số lượng cuộc gọi.
- Chọn 2: Nhập số điện thoại, kiểm tra và thêm vào cuối hàng.
- Chọn 3: Lấy cuộc gọi đầu hàng.
- Chọn 4: Xem cuộc gọi đầu hàng, không xóa.
- Chọn 5: Kết thúc chương trình.
- Nhập sai: Thông báo lỗi.
Sau mỗi thao tác, quay lại menu chính cho đến khi chọn 5.

3. Sơ đồ head, tail
Ban đầu:
head                tail
 ↓                    ↓
CG001 --> CG002 --> CG003 --> None
size = 3


Nhận CG001:
head      tail
 ↓          ↓
CG002 --> CG003 --> None
size = 2


Nhận CG002:
head = tail
     ↓
   CG003 --> None
size = 1


Nhận CG003:
head = None
tail = None
size = 0


Thêm cuộc gọi mới CG004:
head = tail
     ↓
   CG004 --> None
size = 1


Khi lấy hết phần tử, cả head và tail phải về None. Khi thêm vào hàng rỗng, cả hai cùng trỏ đến node mới.
4. Big-O và so với list
Phương thức	Thời gian	Bộ nhớ phụ
enqueue()	O(1)	O(1)
dequeue()	O(1)	O(1)
peek()	O(1)	O(1)
is_empty()	O(1)	O(1)
size()	O(1)	O(1)
incoming()	O(n)	O(1)
answer()	O(1)	O(1)
waiting()	O(n)	O(n)

Vì sao cần cả head và tail?
- head: giúp lấy phần tử đầu hàng trong O(1).
- tail: giúp thêm phần tử cuối hàng trong O(1).
- Nếu không có tail, phải duyệt danh sách để thêm vào cuối, mất O(n).
Vì sao incoming() là O(n)?

Vì phải duyệt hàng chờ để kiểm tra số điện thoại trùng.