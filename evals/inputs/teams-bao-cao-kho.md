# Báo cáo kiểm tra dữ liệu tồn kho, ngày 12/01/2027

## 1. Phạm vi
Kiểm tra dữ liệu tồn của 5 kho (Tân Bình, Thủ Đức, Biên Hòa, Đà Nẵng, Gia Lâm) trên hệ thống mới so với phần mềm cũ, lấy số lúc 7h sáng 12/01. Tổng 18.420 mã hàng.

## 2. Kết quả từng kho
- Tân Bình: 4.210 mã, khớp 4.198, lệch 12. Cả 12 mã lệch do phiếu nhập đêm 11/01 chưa chạy sang.
- Thủ Đức: 3.905 mã, khớp 3.905, không lệch.
- Biên Hòa: 3.760 mã, khớp 3.402, lệch 358. Hệ thống mới đọc nhầm đơn vị thùng thành cái ở nhóm hàng đóng gói lại.
- Đà Nẵng: 3.115 mã, khớp 3.109, lệch 6. Sáu mã này kho đã xuất hủy nhưng chưa làm phiếu.
- Gia Lâm: 3.430 mã, chưa so được vì phần mềm cũ ở kho này mất kết nối từ 10/01.

## 3. Nguyên nhân chính ở Biên Hòa
Bảng quy đổi đơn vị có hai dòng cho cùng một mã: một dòng từ bản nhập tháng 9, một dòng từ bản sửa tháng 11. Chương trình lấy dòng cũ hơn. Bản sửa đã có ở nhánh fix/don-vi-kho, chạy thử trên 358 mã thì khớp 358. Chưa đưa lên máy chính.

## 4. Ảnh hưởng
Số tồn Biên Hòa trên hệ thống mới đang cao hơn thật khoảng 11 lần ở 358 mã. Nếu chuyển hẳn sang hệ thống mới vào 15/01 như kế hoạch thì đơn đặt hàng tự động sẽ không đặt thêm những mã này, dễ thiếu hàng dịp Tết.

## 5. Việc cần làm
1. Đưa bản sửa đơn vị lên máy chính: Trâm làm, xong trong ngày 13/01.
2. Kho Đà Nẵng làm 6 phiếu xuất hủy: anh Vinh, trước 14/01.
3. Nối lại phần mềm cũ ở Gia Lâm để so số: bên hạ tầng, chưa có ngày.
4. Chạy so lại cả 5 kho sáng 14/01.

## 6. Cần quyết
Gia Lâm chưa so được thì có chuyển cùng ngày 15/01 không, hay chuyển bốn kho trước, Gia Lâm sau.

## 7. Ghi chú kỹ thuật
Câu truy vấn so số nằm ở tools/so_ton.sql. Mỗi lần chạy mất khoảng 9 phút. Log ở /var/log/so-ton/2027-01-12.log. Danh sách 376 mã lệch nằm ở file lech-ton-12-01.xlsx.
