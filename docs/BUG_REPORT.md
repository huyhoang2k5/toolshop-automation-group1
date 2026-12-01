# BUG REPORT - TOOLSHOP AUTOMATION GROUP HAH

## 1. Thông tin kiểm thử

- Sprint: Sprint 3 - Buổi 4
- Ngày kiểm thử: 30/11/2026
- Công cụ: Python, pytest, Playwright
- Trình duyệt: Chromium
- PROD: https://practicesoftwaretesting.com
- BUGGY: https://with-bugs.practicesoftwaretesting.com

## 2. Tổng hợp lỗi

| ID | Tên lỗi | Severity | PROD | BUGGY |
|---|---|---|---|---|
| BUG-01 | Thiếu thông báo khi danh sách sản phẩm rỗng | Minor | PASS | FAIL |
| BUG-02 | Sai thành tiền sản phẩm trong giỏ hàng | Major | PASS | FAIL |
| BUG-03 | Nút Home điều hướng sai | Major | PASS | FAIL |
| BUG-04 | Chủ đề Contact chứa thông báo lỗi | Minor | PASS | FAIL |
| BUG-05 | Logo Toolshop không tải được | Minor | PASS | FAIL |

## 3. Chi tiết lỗi

### BUG-01: Thiếu thông báo khi danh sách sản phẩm rỗng

- Severity: Minor
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang chủ Toolshop.
2. Sử dụng Playwright Network Mocking để trả về danh sách sản phẩm rỗng với HTTP 200, data = [] và total = 0.
3. Quan sát khu vực hiển thị sản phẩm.

**Expected result:** Hiển thị thông báo "There are no products found." và không có sản phẩm nào.

**Actual result:** Khu vực sản phẩm trống nhưng không hiển thị thông báo mong đợi.

**Test case:**

`tests/ui/test_network.py::test_network_01_empty_products_shows_no_results`

**Evidence:**

![BUG-01](evidence/bug-01-empty-products.png)

---

### BUG-02: Sai thành tiền sản phẩm trong giỏ hàng

- Severity: Major
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang chủ Toolshop.
2. Chọn sản phẩm Combination Pliers.
3. Thêm một sản phẩm vào giỏ hàng.
4. Mở giỏ hàng và kiểm tra thành tiền.

**Expected result:** Thành tiền của sản phẩm bằng đơn giá nhân số lượng, tương ứng $14.15.

**Actual result:** Thành tiền của dòng sản phẩm là $0.00, trong khi tổng giỏ hàng là $14.15.

**Test case:**

`tests/ui/test_regression.py::test_ui_09_cart_total_matches_line_prices`

**Evidence:**

![BUG-02](evidence/bug-02-cart-total.png)

---

### BUG-03: Nút Home điều hướng sai

- Severity: Major
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang Contact.
2. Nhấn nút Home trên thanh điều hướng.
3. Kiểm tra URL và nội dung trang.

**Expected result:** Điều hướng về trang chủ và hiển thị danh sách sản phẩm.

**Actual result:** Vẫn ở trang Contact. Liên kết Home trỏ đến #/contact thay vì #/.

**Test case:**

`tests/ui/test_regression.py::test_ui_13_home_navigation`

**Evidence:**

![BUG-03](evidence/bug-03-home-navigation.png)

---

### BUG-04: Danh sách chủ đề Contact chứa thông báo lỗi

- Severity: Minor
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang Contact.
2. Nhấn danh sách Select a subject.
3. Kiểm tra các lựa chọn.

**Expected result:** Danh sách chỉ chứa các chủ đề liên hệ hợp lệ và lựa chọn mặc định.

**Actual result:** Danh sách chứa hai lựa chọn không hợp lệ:

- Error 101: Subject not found
- Error 202: Translation error

**Test case:**

`tests/ui/test_regression.py::test_ui_14_contact_subject_options_are_valid`

**Evidence:**

![BUG-04](evidence/bug-04-contact-subject.png)

---

### BUG-05: Logo Toolshop không tải được

- Severity: Minor
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang chủ Toolshop.
2. Quan sát logo ở góc trên bên trái.
3. Kiểm tra thuộc tính naturalWidth của ảnh logo trên BUGGY.

**Expected result:** Logo Toolshop được hiển thị bình thường.

**Actual result:** Logo hiển thị biểu tượng ảnh bị hỏng, naturalWidth = 0.

**Test case:**

`tests/ui/test_regression.py::test_ui_17_brand_logo_loads_correctly`

**Evidence:**

![BUG-05](evidence/bug-05-brand-logo.png)

---

## 4. Kết luận

Nhóm đã xác nhận 5 lỗi thông qua kiểm thử tự động.
Các test phát hiện lỗi đều PASS trên PROD và FAIL trên BUGGY khi kiểm tra riêng.

Phân loại:

- Major: 2 lỗi.
- Minor: 3 lỗi.
- Tổng cộng: 5 lỗi.

Lỗi HTTP 404 khi gọi POST /carts trên BUGGY không được tính vào danh sách vì chưa đủ căn cứ xác định đây là lỗi nghiệp vụ thay vì khác biệt API giữa hai môi trường.

Mức độ nghiêm trọng trong báo cáo là đánh giá đề xuất của nhóm dựa trên ảnh hưởng của từng lỗi.
