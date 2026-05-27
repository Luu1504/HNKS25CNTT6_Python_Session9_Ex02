# Danh sách đơn hàng ban đầu của ca làm việc
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# 1. Thêm đơn hàng mới "GE104" vào cuối danh sách
express_orders.append("GE104")

# 2. Chèn đơn hàng hỏa tốc "GE100-FAST" vào đầu danh sách (vị trí số 0)
express_orders.insert(0, "GE100-FAST")

# 3. Sửa mã đơn hàng nhập sai (lúc này GE102-WRONG đã bị đẩy xuống vị trí số 2)
express_orders[2] = "GE102-UPDATED"

# 4. Xóa đơn hàng bị khách hủy theo đúng giá trị chuỗi tên đơn
express_orders.remove("GE103-CANCEL")

# 5. Lấy đơn hàng đầu tiên (đơn hỏa tốc) ra để tài xế bắt đầu đi giao
current_order = express_orders.pop(0)

# Hiển thị kết quả báo cáo vận hành chính xác theo yêu cầu nghiệp vụ
print(f"Danh sách đơn hàng còn lại: {express_orders}")
print(f"Đơn hàng đang giao: {current_order}")