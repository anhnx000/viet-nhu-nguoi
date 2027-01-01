Thêm job chạy lúc 2h sáng, xóa các dòng trong bảng `audit_log` cũ hơn 90 ngày.

- Số ngày giữ lại chỉnh bằng cờ `LOG_RETENTION_DAYS`, mặc định 90.
- 12 test mới đều xanh.

Lưu ý khi merge: lần chạy đầu sẽ xóa khoảng 4 triệu dòng. Dòng đã xóa thì revert code không lấy lại được.
