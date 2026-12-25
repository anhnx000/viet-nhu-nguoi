**Tiêu đề:** Thêm `note` và `delivery_slot` vào payload gửi sang kho khi tạo đơn hàng

**Mô tả:**

Ở API tạo đơn hàng, thêm 2 trường `note` và `delivery_slot` vào payload gửi sang kho. Cả hai đều không bắt buộc: đơn thiếu một hoặc cả hai trường vẫn được tạo và gửi sang kho bình thường.

Các trường khác trong payload và phần còn lại của API giữ nguyên.