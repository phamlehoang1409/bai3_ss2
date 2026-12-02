Phân tích và thiết kế: check-in Vietjet

1. Input và Output của từng chức năng
Chức năng 1 (Xem danh sách hành khách):
Đầu vào là lựa chọn cách xem (1 toàn bộ, 2 k người đầu, 3 k người cuối) và số k (chuỗi).
Hợp lệ: in các hành khách tương ứng theo số thứ tự; xem toàn bộ có thêm dòng Tổng số hành khách; nếu k lớn hơn số người thì in tất cả.
Bẫy (k không phải số nguyên dương như 0, âm, số thực, chữ hoặc trống): in "Lỗi: Số hành khách phải là số nguyên dương"; menu phụ sai in "Lựa chọn không hợp lệ.".

Chức năng 2 (Check-in hành khách):
Đầu vào là mã đặt chỗ, họ tên, hành lý (kg).
Hợp lệ: chuẩn hóa mã, chèn đúng vị trí để danh sách vẫn tăng dần, in "Đã check-in <MÃ> ở vị trí <i>/<n>." (mã nhỏ nhất vào vị trí 1, lớn nhất vào cuối).
Bẫy (mã không đúng 2 chữ cái rồi 3 chữ số, mã đã check-in, họ tên trống, hành lý không phải số nguyên từ 0 đến 40): báo ValueError tương ứng, chương trình in "Lỗi: <thông báo>", danh sách giữ nguyên.

Chức năng 3 (Tra cứu mã đặt chỗ):
Đầu vào là lựa chọn cách tìm (1 tìm tuần tự, 2 tìm có dừng sớm) và mã đặt chỗ.
Hợp lệ: in thông tin hành khách tìm thấy kèm số lần so sánh mã.
Bẫy (mã không có trong danh sách): in "không có <MÃ>" kèm số lần so sánh; menu phụ sai in "Lựa chọn không hợp lệ.".

Chức năng 4 (Thống kê hành lý):
Đầu vào là danh sách hành khách.
Hợp lệ: in "Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.", dùng bộ nhớ phụ O(1).

Menu chính (Chọn chức năng từ 1 đến 5):
Hợp lệ: 1 đến 4 chạy chức năng tương ứng, 5 in "Đóng quầy check-in. Chúc chuyến bay tốt đẹp!" rồi thoát.
Bẫy (chọn ngoài 1 đến 5 hoặc chữ): in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." và hỏi lại.

2. Luồng chương trình
Bước 1: Khởi tạo danh sách mẫu bằng make_passengers().
Bước 2: Lặp vô hạn, gọi show_menu() và đọc lựa chọn của người dùng.
Bước 3: Rẽ nhánh theo lựa chọn 1, 2, 3, 4 hoặc thoát ở 5; lựa chọn sai thì báo lỗi và lặp lại.

3. Số lần so sánh của hai cách tìm với 6 hành khách mẫu
Mã DN452: tìm tuần tự 4 lần, tìm có dừng sớm 4 lần.
Mã CA000: tìm tuần tự 6 lần, tìm có dừng sớm 3 lần.
Mã AA000: tìm tuần tự 6 lần, tìm có dừng sớm 1 lần.
Mã ZZ999: tìm tuần tự 6 lần, tìm có dừng sớm 6 lần.
Nhận xét: dừng sớm có lợi khi mã không tồn tại và nhỏ hơn nhiều phần tử trong danh sách (dừng ngay khi gặp mã lớn hơn). Dừng sớm không có lợi khi mã có tồn tại (bằng số bước tìm tuần tự) hoặc mã lớn hơn mọi mã đang có (vẫn duyệt hết n phần tử).
Big-O xấu nhất của cả hai cách đều là O(n).

4. Chi phí check-in giữ thứ tự và bộ nhớ phụ của thống kê
Check-in giữ thứ tự tốn O(n) bước: tối đa n bước duyệt tìm vị trí chèn (cũng như kiểm tra trùng mã) và tối đa n bước dời phần tử sang phải khi chèn vào đầu danh sách.
Chức năng 4 chỉ cần bộ nhớ phụ O(1) vì chỉ dùng hai biến đếm và cộng dồn (tổng kg và số người vượt 20 kg), không tạo thêm danh sách phụ nào theo n.
