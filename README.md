# E-Commerce Test Automation Suite

Viết test script thực hiện kiểm thử các tính năng sau ở trang https://www.saucedemo.com/

## Cài đặt

1. **Clone repository** (nếu có):
```bash
git clone https://github.com/bichle04/ecommerce_test.git
cd ecommerce_test
```

2. **Cài đặt dependencies**:
```bash
pip install -r requirements.txt
```

## Cấu trúc Test

```
tests/
├── conftest.py              # Setup chung cho tất cả tests
├── test_login.py           # Test đăng nhập (5 cases)
├── test_add_to_cart.py     # Test thêm vào giỏ hàng (5 cases)
├── test_rm_from_cart.py    # Test xóa khỏi giỏ hàng (4 cases)
├── test_sort_products.py   # Test sắp xếp sản phẩm (2 cases)
└── test_checkout_process.py # Test quy trình thanh toán (6 cases)
```

## Chạy Tests

### Chạy tất cả tests:
```bash
python -m pytest tests/ -v
```

### Chạy test cụ thể:
```bash
python -m pytest tests/test_login.py -v
python -m pytest tests/test_add_to_cart.py -v
python -m pytest tests/test_rm_from_cart.py -v
python -m pytest tests/test_sort_products.py -v
python -m pytest tests/test_checkout_process.py -v
```

## Test Cases Coverage

### **Login Tests**
- Đăng nhập thành công với username và password hợp lệ.
- Đăng nhập thất bại với username hợp lệ và password không hợp lệ.
- Đăng nhập thất bại với username không hợp lệ và password hợp lệ.
- Đăng nhập thất bại với cả username và password không hợp lệ.
- Để trống username và/hoặc password.

### **Add to Cart Tests**
- Thêm một sản phẩm từ trang danh mục vào giỏ hàng.
- Xác minh số lượng sản phẩm trên biểu tượng giỏ hàng.
- Kiểm tra sản phẩm vừa thêm có hiển thị trong trang giỏ hàng không.
- Thêm nhiều sản phẩm khác nhau.

### **Remove from Cart Tests**
- Thêm một sản phẩm vào giỏ hàng.
- Xóa sản phẩm đó khỏi giỏ hàng.
- Xác minh giỏ hàng trống hoặc số lượng sản phẩm được cập nhật.
- Xóa sản phẩm trực tiếp từ trang danh mục (nút "Remove" từ trang danh sách sản phẩm).

### **Sort Products Tests**
- Chọn sắp xếp theo "Tên (A-Z)".
- Xác minh thứ tự tên sản phẩm.
- Chọn sắp xếp theo "Giá (Thấp-Cao)".
- Xác minh thứ tự giá sản phẩm.

### **Checkout Process Tests**
- Đăng nhập
- Thêm một hoặc nhiều sản phẩm vào giỏ hàng.
- Nhấp vào nút "Checkout".
- Điền thông tin cá nhân (First Name, Last Name, Zip/Postal Code).
- Nhấp vào "Continue".
- Kiểm tra trang tổng quan đơn hàng (Overview Page) có hiển thị đúng sản phẩm và tổng tiền không.
- Nhấp vào "Finish".
- Xác minh thông báo đặt hàng thành công.
- Kiểm thử với các trường thông tin cá nhân bị bỏ trống hoặc không hợp lệ.


## Về việc xóa pytest.ini

**Nếu xóa file `pytest.ini`:**
- Mất cấu hình custom markers
- Mất default options (`-v --tb=short`)
- Pytest sẽ dùng default discovery rules
- Tests vẫn chạy được bình thường
- Chỉ cần thêm options vào command line

**Khuyến nghị:** Nên giữ `pytest.ini` để có cấu hình nhất quán!