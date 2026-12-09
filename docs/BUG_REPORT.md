# BUG REPORT - TOOLSHOP AUTOMATION GROUP HAH

## 1. Thông tin kiểm thử

- Sprint: Sprint 3 - Buổi 4
- Ngày kiểm thử: 30/11/2026
- Công cụ: Python, pytest, Playwright
- Trình duyệt: Chromium
- PROD UI: `https://practicesoftwaretesting.com` (`ROUTE_PREFIX=""`)
- PROD API: `https://api.practicesoftwaretesting.com`
- BUGGY UI: `https://with-bugs.practicesoftwaretesting.com` (`ROUTE_PREFIX="/#"`)
- BUGGY API: `https://api-with-bugs.practicesoftwaretesting.com`

## 2. Tổng hợp lỗi

| ID | Tên lỗi | Severity | PROD | BUGGY |
|---|---|---|---|---|
| BUG-01 | Thiếu thông báo khi danh sách sản phẩm rỗng | Minor | PASS | FAIL |
| BUG-02 | Sai thành tiền sản phẩm trong giỏ hàng | Major | PASS | FAIL |
| BUG-03 | Nút Home điều hướng sai | Major | PASS | FAIL |
| BUG-04 | Chủ đề Contact chứa thông báo lỗi | Minor | PASS | FAIL |
| BUG-05 | Logo Toolshop không tải được | Minor | PASS | FAIL |

## 3. Hướng dẫn tái hiện lỗi

### 3.1. Thiết lập biến môi trường BUGGY

Môi trường BUGGY sử dụng cơ chế điều hướng dạng hash (`/#/contact`, `/#/auth/login`), vì vậy cần khai báo `ROUTE_PREFIX="/#"` cùng với `BASE_URL` và `API_URL` trước khi chạy pytest.

Trên Windows PowerShell:

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
```

Trên macOS / Linux (Bash hoặc Zsh):

```bash
export BASE_URL="https://with-bugs.practicesoftwaretesting.com"
export API_URL="https://api-with-bugs.practicesoftwaretesting.com"
export ROUTE_PREFIX="/#"
```

### 3.2. Tái hiện trên môi trường Docker cục bộ (tương đương CI)

Nếu website công khai phản hồi chậm hoặc cần đối chiếu giống môi trường GitHub Actions CI, có thể khởi chạy bản BUGGY cục bộ bằng Docker:

```bash
SPRINT=sprint5-with-bugs bash toolshop/start.sh
export BASE_URL="http://localhost:4200"
export API_URL="http://localhost:8091"
export ROUTE_PREFIX="/#"
```

Sau khi hoàn tất kiểm thử, dừng và dọn container bằng lệnh:

```bash
docker compose -f toolshop/docker-compose.yml down
```

### 3.3. Chạy bộ test tái hiện 5 lỗi và thu thập Playwright Trace

Chạy riêng 5 bài kiểm thử tương ứng với 5 lỗi đã xác nhận và lưu lại file trace khi test thất bại:

```bash
python -m pytest \
  tests/ui/test_network.py::test_network_01_empty_products_shows_no_results \
  tests/ui/test_regression.py::test_ui_09_cart_total_matches_line_prices \
  tests/ui/test_regression.py::test_ui_13_home_navigation \
  tests/ui/test_regression.py::test_ui_14_contact_subject_options_are_valid \
  tests/ui/test_regression.py::test_ui_17_brand_logo_loads_correctly \
  -v --tracing retain-on-failure --output test-results/buggy
```

Mở Playwright Trace Viewer để kiểm tra từng bước thao tác, trạng thái DOM, console và phản hồi mạng tại thời điểm xảy ra lỗi:

```bash
python -m playwright show-trace test-results/buggy/<thu-muc-test>/trace.zip
```

### 3.4. Đối chiếu kết quả với môi trường PROD

Để xác nhận lỗi thuộc về ứng dụng BUGGY (không phải lỗi kịch bản hay locator), chuyển biến môi trường về PROD và chạy lại cùng lệnh kiểm thử:

- Windows PowerShell:
  ```powershell
  $env:BASE_URL="https://practicesoftwaretesting.com"
  $env:API_URL="https://api.practicesoftwaretesting.com"
  $env:ROUTE_PREFIX=""
  ```
- macOS / Linux:
  ```bash
  export BASE_URL="https://practicesoftwaretesting.com"
  export API_URL="https://api.practicesoftwaretesting.com"
  export ROUTE_PREFIX=""
  ```

Trên PROD, cả 5 bài kiểm thử trên đều **PASS**.

## 4. Chi tiết lỗi

### BUG-01: Thiếu thông báo khi danh sách sản phẩm rỗng

- Severity: Minor
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang chủ Toolshop.
2. Sử dụng Playwright Network Mocking để trả về danh sách sản phẩm rỗng với HTTP 200, `data = []` và `total = 0`.
3. Quan sát khu vực hiển thị sản phẩm.

**Expected result:** Hiển thị thông báo `"There are no products found."` và không có sản phẩm nào.

**Actual result:** Khu vực sản phẩm trống nhưng không hiển thị thông báo mong đợi.

**Test case:**

`tests/ui/test_network.py::test_network_01_empty_products_shows_no_results`

**Lệnh tái hiện nhanh:**

```bash
python -m pytest tests/ui/test_network.py::test_network_01_empty_products_shows_no_results -v --tracing retain-on-failure
```

**Evidence:**

![BUG-01](evidence/bug-01-empty-products.png)

---

### BUG-02: Sai thành tiền sản phẩm trong giỏ hàng

- Severity: Major
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang chủ Toolshop.
2. Chọn sản phẩm đầu tiên trong danh sách (ví dụ: Combination Pliers).
3. Thêm một sản phẩm vào giỏ hàng và chờ số lượng trên biểu tượng giỏ hàng cập nhật lên `1`.
4. Mở giỏ hàng và đối chiếu thành tiền từng dòng (`data-test="line-price"`) với tổng tiền giỏ hàng (`data-test="cart-total"`).

**Expected result:** Thành tiền của sản phẩm bằng đơn giá nhân số lượng, khớp với tổng tiền giỏ hàng (ví dụ: `$14.15`).

**Actual result:** Thành tiền của dòng sản phẩm hiển thị `$0.00`, trong khi tổng giỏ hàng là `$14.15`.

**Test case:**

`tests/ui/test_regression.py::test_ui_09_cart_total_matches_line_prices`

**Lệnh tái hiện nhanh:**

```bash
python -m pytest tests/ui/test_regression.py::test_ui_09_cart_total_matches_line_prices -v --tracing retain-on-failure
```

**Evidence:**

![BUG-02](evidence/bug-02-cart-total.png)

---

### BUG-03: Nút Home điều hướng sai

- Severity: Major
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang Contact (`/#/contact`).
2. Nhấn nút Home (`data-test="nav-home"`) trên thanh điều hướng.
3. Kiểm tra URL và danh sách sản phẩm trên trang.

**Expected result:** Điều hướng về trang chủ (`/#/`) và hiển thị danh sách sản phẩm.

**Actual result:** Vẫn ở trang Contact. Liên kết Home trỏ đến `#/contact` thay vì `#/`.

**Test case:**

`tests/ui/test_regression.py::test_ui_13_home_navigation`

**Lệnh tái hiện nhanh:**

```bash
python -m pytest tests/ui/test_regression.py::test_ui_13_home_navigation -v --tracing retain-on-failure
```

**Evidence:**

![BUG-03](evidence/bug-03-home-navigation.png)

---

### BUG-04: Danh sách chủ đề Contact chứa thông báo lỗi

- Severity: Minor
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang Contact (`/#/contact`).
2. Nhấn danh sách Select a subject (`data-test="subject"`).
3. Kiểm tra toàn bộ các thẻ `<option>` trong danh sách.

**Expected result:** Danh sách chỉ chứa các chủ đề liên hệ hợp lệ và lựa chọn mặc định.

**Actual result:** Danh sách chứa hai lựa chọn mang nội dung thông báo lỗi:

- `Error 101: Subject not found`
- `Error 202: Translation error`

**Test case:**

`tests/ui/test_regression.py::test_ui_14_contact_subject_options_are_valid`

**Lệnh tái hiện nhanh:**

```bash
python -m pytest tests/ui/test_regression.py::test_ui_14_contact_subject_options_are_valid -v --tracing retain-on-failure
```

**Evidence:**

![BUG-04](evidence/bug-04-contact-subject.png)

---

### BUG-05: Logo Toolshop không tải được

- Severity: Minor
- Status: Confirmed

**Steps to reproduce:**

1. Mở trang chủ Toolshop.
2. Quan sát logo thương hiệu ở góc trên bên trái.
3. Kiểm tra thuộc tính `complete` và `naturalWidth` của phần tử ảnh logo trên BUGGY.

**Expected result:** Logo Toolshop tải thành công và hiển thị bình thường (`naturalWidth > 0`).

**Actual result:** Logo hiển thị biểu tượng ảnh bị hỏng, `naturalWidth = 0`.

**Test case:**

`tests/ui/test_regression.py::test_ui_17_brand_logo_loads_correctly`

**Lệnh tái hiện nhanh:**

```bash
python -m pytest tests/ui/test_regression.py::test_ui_17_brand_logo_loads_correctly -v --tracing retain-on-failure
```

**Evidence:**

![BUG-05](evidence/bug-05-brand-logo.png)

---

## 5. Kết luận

Nhóm đã xác nhận 5 lỗi thông qua kiểm thử tự động.
Các test phát hiện lỗi đều PASS trên PROD và FAIL trên BUGGY khi kiểm tra riêng.

Phân loại:

- Major: 2 lỗi.
- Minor: 3 lỗi.
- Tổng cộng: 5 lỗi.

Lỗi HTTP 404 khi gọi POST /carts trên BUGGY không được tính vào danh sách vì chưa đủ căn cứ xác định đây là lỗi nghiệp vụ thay vì khác biệt API giữa hai môi trường.

Mức độ nghiêm trọng trong báo cáo là đánh giá đề xuất của nhóm dựa trên ảnh hưởng của từng lỗi.
