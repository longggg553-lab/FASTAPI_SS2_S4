# ===========================
# PHÂN TÍCH INPUT / OUTPUT
# ===========================

# Input:
# Danh sách books gồm các thông tin:
# id, title và quantity.

# Output:
# API GET /books/low-stock trả về:
# - message
# - data là danh sách các sách có quantity <= 5

# Điều kiện xác định sách sắp hết hàng:
# quantity <= 5

# Nếu sách thiếu trường quantity thì bỏ qua.
# Nếu quantity < 0 thì bỏ qua vì dữ liệu không hợp lệ.
# Nếu không có sách nào sắp hết hàng thì trả về:
# {
#     "message": "Không có sách nào sắp hết hàng",
#     "data": []
# }



# ===========================
# CÁC BƯỚC XỬ LÝ
# ===========================

# Bước 1: Khởi tạo FastAPI.
# Bước 2: Khai báo danh sách books.
# Bước 3: Tạo endpoint GET /books/low-stock.
# Bước 4: Tạo danh sách rỗng để lưu kết quả.
# Bước 5: Duyệt từng quyển sách.
# Bước 6: Nếu thiếu quantity thì bỏ qua.
# Bước 7: Nếu quantity < 0 thì bỏ qua.
# Bước 8: Nếu quantity <= 5 thì thêm vào kết quả.
# Bước 9: Nếu không có kết quả thì trả về:
#         message và data rỗng.
# Bước 10: Nếu có kết quả thì trả về:
#          message và danh sách sách sắp hết hàng.