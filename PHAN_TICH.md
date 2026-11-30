# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng            | Dữ liệu nhập (kiểu)                   | Kết quả in ra khi hợp lệ                                                                     | Thông báo trong các bẫy 
|----------------------|---------------------------------------|----------------------------------------------------------------------------------------------|
| 1                    |số lượt cần xem k (int)                |danh sách k lượt gần nhất, lượt mới nhất hiện thị trước                                       | lỗi: số lượt phải là số nguyên dương
| 2                    |mã thẻ (str). giờ quẹt dạng HH:MM (str)|đã ghi lượt VT5000 lúc 14:00                                                                  | lỗi: mã thẻ phải gồm VT và 4 chữ số; lỗi: giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59, lỗi: giờ quẹt không được sớm hơn lượt trước (<HH:MM>)
| 3 (số lượt)          |lựa chọn tra cứu (str), mã thẻ(str)    |thẻ VT1024 quẹt 3 lượt                                                                        |Lựa chọn không hợp lệ
| 3 (giờ đông nhất)    |lựa chọn tra cứu (str)                 |hiện số giờ có số lượt quẹt nhiều nhất và số lượt tương ứng, nếu có nhiều giờ chọn giờ sớm hơn|Lựa chọn không hợp lệ
| 4                    |không cần                              |in bảng thời gian thực hiện thao tác đếm lượt thẻ và tìm giờ đông nhất                        | 
| Menu chính, menu phụ |lựa chọn chức năng (str)               |thực hiện chức năng tương ứng 1-5                                                             | lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5

## 2. Luồng chương trình
tạo nhật ký quẹt thẻ mak_logs và menu chính
người dùng chọn chức năng 1-5
chọn 1: xem các lượt quẹt gần nhất
chọn 2: ghi lượt quẹt mới
chọn 3: tra cứu số lượt theo thẻ hoặc đông giờ nhất
chọn 4: đo hiệu năng chương trình
chọn 5: thoát chương trình
kiểm tra dữ liệu đầu vào, không hợp lệ hiện thông báo lỗi
chọn thoát thì kết thức chương trình, quay lại menu chính
## 3. Big-O

| Thao tác     |Thời gian|Bộ nhớ phụ| Lý do 
|--------------|---------|----------|---
|parse_time()  |O(1)     |O(1)      | kiểm tra và chuyển đổi giờ có độ dài  cố định
|latest()      |O(k)     |O(k)      | lấy tối đa kk lượt quẹt gần nhất và tạo danh sách kết quả mới
|add_swipe()   |O(1)     |O(1)      | kiểm tra mã thẻ, thười gian và thêm vào cuối danh sách
|count_card()  |O(n)     |O(1)      | duyệt toàn bộ n lượt quẹt để đếm số lượt của 1 thẻ
|busiest_hour()|O(n)     |O(1)      | duyệt n lượt quẹt và dùng danh sách cố định gồm 24 bộ đếm
|benchmark()   |O(m x n) |O(n)      | mỗi kịch thước n tạo nhật ký và đo thời gian m lần

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:Python 3.14.5

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 |1.722 | 1.898|
| 40.000 |3.659 | 2.792|
| 80.000 | 5.969| 6.925|

Nhận xét:
số lượng tăng, thời gian thực hiện cả hai hàm tăng
count_card có thời gian chạy tăng từ 1.722 ms lên 5.969 ms khi dữ liệu tăng từ 20 000 lên 80 000 lượt
hàm busiest_hour() có thời gian chạy tăng từ 1.898 ms lên 6.925 ms trong cùng khoảng dữ liệu
khi số lượt quẹt tăng, thời gian xử lý cũng tăng theo
kết quả đo có thể thay đổi tùy thuộc vào cấu hình máy tính và tình trạng hoạt động của máy