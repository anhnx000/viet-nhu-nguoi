Gộp các tag trùng tên trong bảng `tags`.

- Migration 0107 giữ tag cũ nhất, trỏ bài viết sang tag đó rồi xóa các tag còn lại.
- Chạy thử trên staging: 1.240 tag còn 890.
- Cả bộ 76 test xanh.

Lưu ý: migration này không lùi lại được, revert code không tách lại được các tag đã gộp.
