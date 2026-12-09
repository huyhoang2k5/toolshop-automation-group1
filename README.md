# Toolshop Automation Testing — Group HAH

[![CI](https://github.com/huyhoang2k5/toolshop-automation-group1/actions/workflows/ci.yml/badge.svg)](https://github.com/huyhoang2k5/toolshop-automation-group1/actions/workflows/ci.yml)

## Giới thiệu dự án

Đây là repository thực hiện đồ án nhóm môn **Automation Testing**, tập trung xây dựng và phát triển hệ thống kiểm thử tự động cho ứng dụng Toolshop.

Dự án sử dụng **Python, pytest, Playwright** và **Page Object Model (POM)** để tổ chức mã nguồn, thực hiện kiểm thử giao diện, API và tích hợp quy trình kiểm thử tự động trên GitHub.

Các nội dung được triển khai theo từng buổi học, kế thừa và mở rộng từ những chức năng đã xây dựng trước đó.

## Tiến độ thực hiện

| Buổi | Nội dung | Kết quả |
|---|---|---|
| Buổi 1 — 04/11 | Xây dựng framework và Smoke Testing | Hoàn thành Sprint 1 |
| Buổi 2 — 11/11 | API Testing, Parametrize, Network Mocking và UI Regression | 22 tests passed tại máy |
| Buổi 3 — 18/11 | BDD, Gherkin và GitHub Actions CI | 24 tests passed tại máy, CI xanh trên 3 trình duyệt |
| Buổi 4 — 25/11 | Bug Hunting, Trace Viewer, AI Testing và BUGGY CI | PROD: 30 passed; BUGGY: 24 passed, 6 failed; phát hiện 5 lỗi thật |

## Buổi 1 — Xây dựng nền tảng kiểm thử

Trong buổi đầu tiên, nhóm tập trung thiết lập môi trường và xây dựng cấu trúc dự án kiểm thử tự động theo mô hình Page Object Model.

Các nội dung chính gồm:
- Thiết lập Python, pytest và Playwright.
- Tổ chức Page Object để quản lý locator và thao tác trên giao diện.
- Cấu hình fixtures, markers và các thông số môi trường.
- Xây dựng 4 bài kiểm thử Smoke Test cho các chức năng cơ bản của Toolshop.
- Làm quen với quy trình quản lý mã nguồn, tạo nhánh và Pull Request trên GitHub.

**Kết quả:** Hoàn thành Sprint 1, xây dựng bộ khung kiểm thử và merge Pull Request #1.

[**Xem mã nguồn Buổi 1**](https://github.com/huyhoang2k5/toolshop-automation-group1/tree/d991bfb) · [**Pull Request #1**](https://github.com/huyhoang2k5/toolshop-automation-group1/pull/1)

## Buổi 2 — Kiểm thử API và mở rộng kiểm thử giao diện

Tiếp nối nền tảng đã xây dựng, nhóm mở rộng phạm vi kiểm thử để đánh giá cả giao diện và hoạt động của các API.

Các nội dung chính gồm:
- Kiểm thử API bằng Playwright APIRequestContext.
- Kiểm tra phản hồi HTTP, dữ liệu JSON, trường hợp lỗi và xác thực bằng token.
- Áp dụng tham số hóa dữ liệu kiểm thử với pytest.
- Sử dụng Network Mocking để kiểm tra giao diện khi phản hồi mạng thay đổi.
- Bổ sung các bài kiểm thử hồi quy giao diện.
- Tái sử dụng fixtures và Page Object để giảm mã nguồn trùng lặp.

**Kết quả:** Hoàn thành bộ kiểm thử Sprint 2 với **22/22 trường hợp passed tại máy**; Pull Request #2 đã merge.

[**Xem mã nguồn Buổi 2**](https://github.com/huyhoang2k5/toolshop-automation-group1/tree/106eb05) · [**Pull Request #2**](https://github.com/huyhoang2k5/toolshop-automation-group1/pull/2)

## Buổi 3 — BDD và tích hợp kiểm thử liên tục

Ở buổi thứ ba, nhóm triển khai phương pháp kiểm thử hướng hành vi (BDD) và thiết lập quy trình tự động chạy kiểm thử trên GitHub Actions.

Các nội dung chính gồm:
- Viết kịch bản kiểm thử bằng Gherkin.
- Sử dụng Feature, Scenario Outline và Examples để mô tả luồng nghiệp vụ.
- Kết nối các bước BDD với Page Object thông qua pytest-bdd.
- Thiết lập môi trường Toolshop phục vụ kiểm thử CI.
- Cấu hình GitHub Actions chạy trên Chromium, Firefox và WebKit.
- Tạo báo cáo kiểm thử HTML và cấu hình thu thập Playwright trace.
- Bổ sung badge trạng thái CI vào README.

**Kết quả:** **24/24 trường hợp passed tại máy**. Workflow GitHub Actions đã chạy thành công trên cả ba trình duyệt. Pull Request #3 đã merge vào main.

[**Xem mã nguồn Buổi 3**](https://github.com/huyhoang2k5/toolshop-automation-group1/tree/1a47593) · [**Pull Request #3**](https://github.com/huyhoang2k5/toolshop-automation-group1/pull/3)

## Buổi 4 — Bug Hunting, Trace Viewer và AI Testing

Các nội dung chính gồm:
- Rà soát và siết chặt assertion.
- Phân tích lỗi bằng Playwright Trace Viewer.
- Kiểm thử trên hai môi trường PROD và BUGGY.
- Phát hiện và viết báo cáo 5 lỗi thực tế kèm ảnh minh chứng.
- Sử dụng AI viết test, rà soát và cải thiện qua hai commit.
- Bổ sung job BUGGY vào GitHub Actions với continue-on-error.

**Kết quả kiểm thử tại máy:**

| Môi trường | Tổng số test | Passed | Failed |
|---|---:|---:|---:|
| PROD | 30 | 30 | 0 |
| BUGGY | 30 | 24 | 6 |

**Báo cáo lỗi:** [BUG_REPORT.md](docs/BUG_REPORT.md)

**Commit triển khai Sprint 3:** `242e862`.

## Phân công thành viên

| Thành viên | Công việc phụ trách |
|---|---|
| Huy Hoàng | Xây dựng framework, Page Object Model, Smoke Testing, GitHub Actions CI, tích hợp mã nguồn, kiểm thử BUGGY và hoàn thiện README. |
| Hưng | API Testing, Parametrize, Network Mocking, kiểm thử hồi quy, phân tích lỗi và viết báo cáo lỗi. |
| Ân | BDD với Gherkin, kiểm thử hồi quy giao diện, siết assertion, sử dụng AI viết và rà soát test, thu thập ảnh minh chứng. |

Các thành viên phối hợp kiểm thử, review mã nguồn và hoàn thiện đồ án qua từng Sprint.

## Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python | Ngôn ngữ lập trình kiểm thử |
| pytest | Framework tổ chức và chạy test |
| Playwright | Tự động hóa trình duyệt và kiểm thử API |
| pytest-bdd | Triển khai kiểm thử hướng hành vi |
| Page Object Model | Tổ chức và tái sử dụng thao tác giao diện |
| Git và GitHub | Quản lý phiên bản, Pull Request và review |
| GitHub Actions | Tự động chạy bộ kiểm thử trên CI |
| Docker | Khởi chạy môi trường Toolshop trong CI |

## Cấu trúc dự án

```text
toolshop-automation-group1/
├── .github/workflows/     # GitHub Actions CI
├── pages/                 # Page Object Model
├── tests/
│   ├── api/               # API Testing
│   ├── bdd/               # BDD Testing
│   ├── data/              # Dữ liệu kiểm thử
│   └── ui/                # UI Testing
├── docs/
│   ├── BUG_REPORT.md      # Báo cáo 5 lỗi thực tế
│   └── evidence/          # Ảnh minh chứng và Trace Viewer
├── toolshop/              # Cấu hình Toolshop cho CI
├── conftest.py            # Fixtures dùng chung
├── pytest.ini             # Cấu hình pytest
├── requirements.txt       # Thư viện Python
└── README.md              # Tài liệu dự án
```

## Cài đặt và chạy kiểm thử

Yêu cầu Python 3.12 và môi trường Toolshop đang hoạt động.

### Cài đặt trên Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium
```

### Chạy kiểm thử trên môi trường PROD

```powershell
$env:BASE_URL="https://practicesoftwaretesting.com"
$env:API_URL="https://api.practicesoftwaretesting.com"
$env:ROUTE_PREFIX=""
python -m pytest tests/ -v
```

Kết quả đã kiểm chứng tại máy: **30 passed**.

### Chạy kiểm thử trên môi trường BUGGY

```powershell
$env:BASE_URL="https://with-bugs.practicesoftwaretesting.com"
$env:API_URL="https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX="/#"
python -m pytest tests/ -v
```

Kết quả đã kiểm chứng tại máy: **24 passed, 6 failed**.

Các test thất bại trên BUGGY được phân tích trong [BUG_REPORT.md](docs/BUG_REPORT.md).

### Khôi phục cấu hình môi trường

```powershell
Remove-Item Env:BASE_URL, Env:API_URL, Env:ROUTE_PREFIX
```

### Gỡ lỗi bằng Playwright Trace Viewer

```powershell
python -m pytest tests/ -v --tracing retain-on-failure
```

Mở file trace.zip tương ứng với test thất bại bằng Playwright Trace Viewer để phân tích thao tác, assertion, ảnh giao diện và phản hồi mạng.

Trong GitHub Actions, Toolshop được khởi chạy bằng Docker thay vì sử dụng website công khai. Job BUGGY sử dụng continue-on-error và không thuộc các status check bắt buộc của main.

### Chạy toàn bộ bài kiểm thử

```powershell
python -m pytest tests/ -v
```

### Chạy riêng Smoke Test

```powershell
python -m pytest -m smoke -v
```

### Chạy riêng API Test

```powershell
python -m pytest -m api -v
```

Bộ kiểm thử API gồm 10 test case trong `tests/api/test_api.py` và `tests/api/test_parametrize.py` (kết hợp dữ liệu tham số hóa từ `tests/data/api_cases.json`), sử dụng `Playwright APIRequestContext` để kiểm tra:
- Trạng thái dịch vụ (`GET /status`) và cấu trúc JSON danh sách sản phẩm (`GET /products`).
- Phản hồi từ chối truy cập `401 Unauthorized` khi gọi các endpoint bảo vệ (`/users/me`, `/users/999999`) không kèm Bearer token.
- Luồng đăng ký tài khoản kiểm thử tự động mỗi phiên chạy, đăng nhập lấy Bearer token và truy xuất hồ sơ `GET /users/me`.
- Khởi tạo giỏ hàng qua `POST /carts` (`201 Created` trên PROD; trả về `404` trên API BUGGY công khai).

### Chạy riêng BDD Test

```powershell
python -m pytest -m bdd -v
```

Bộ kiểm thử BDD sử dụng `pytest-bdd` kết nối kịch bản Gherkin `Scenario Outline` trong `tests/bdd/features/search.feature` (với bảng `Examples` cho từ khóa `pliers` và `hammer`) với các step definitions tại `tests/bdd/test_search_bdd.py`. Các bước tái sử dụng `HomePage`, đồng bộ qua trạng thái `search_completed` và xác nhận mọi sản phẩm hiển thị đều chứa từ khóa tìm kiếm (không phân biệt hoa thường).

### Tái hiện lỗi trên môi trường BUGGY

Quy trình thiết lập biến môi trường trên Windows PowerShell, macOS/Linux, khởi chạy Docker cục bộ và lệnh chạy tái hiện từng lỗi kèm thu thập Playwright Trace được trình bày chi tiết tại mục **Hướng dẫn tái hiện lỗi** trong [BUG_REPORT.md](docs/BUG_REPORT.md).

Các URL và thông tin cấu hình môi trường được quản lý qua fixtures và biến môi trường. Không đưa token, file `.env` hoặc dữ liệu nhạy cảm lên GitHub.

## Minh chứng kiểm thử

### Kết quả GitHub Actions Sprint 3

![GitHub Actions Sprint 3](docs/evidence/ci-sprint3.png)

Workflow CI #9 trên nhánh feature/sprint3 đã chạy thành công:
- Chromium, Firefox và WebKit: PASS.
- BUGGY: 23 passed, 7 failed.
- Workflow tổng thể: Success nhờ continue-on-error cho job BUGGY.
- Artifacts: 4 báo cáo HTML và 1 bộ Playwright traces.

So với kết quả local, BUGGY CI có thêm một test thất bại liên quan đến xác thực email. Trace cho thấy email sai định dạng được đánh dấu ng-valid. Lỗi này chưa được tính vào 5 lỗi chính thức do chưa kiểm chứng lại trên cùng môi trường Docker.

### Playwright Trace Viewer

Ảnh minh chứng lỗi điều hướng Home trên môi trường BUGGY. Khi người dùng nhấn Home, ứng dụng vẫn ở trang Contact thay vì trở về trang chủ.

![Playwright Trace Viewer](docs/evidence/bug-03-home-navigation.png)

Xem toàn bộ 5 lỗi và ảnh minh chứng tại [BUG_REPORT.md](docs/BUG_REPORT.md).

## Danh sách test case

| STT | Test case | Nhóm | PROD | BUGGY |
|---:|---|---|---|---|
| 1 | Kiểm tra API status | API | PASS | PASS |
| 2 | Kiểm tra JSON danh sách sản phẩm | API | PASS | PASS |
| 3 | Truy cập profile không có token | API | PASS | PASS |
| 4 | Truy cập profile có token | API | PASS | PASS |
| 5 | Tạo giỏ hàng qua API | API | PASS | FAIL |
| 6 | Truy cập /users/me trái phép | Parametrize | PASS | PASS |
| 7 | Truy cập /users/999999 trái phép | Parametrize | PASS | PASS |
| 8 | Kiểm tra status từ dữ liệu JSON | Parametrize | PASS | PASS |
| 9 | Kiểm tra products từ dữ liệu JSON | Parametrize | PASS | PASS |
| 10 | Kiểm tra unauthorized profile từ JSON | Parametrize | PASS | PASS |
| 11 | Tìm kiếm pliers | BDD | PASS | PASS |
| 12 | Tìm kiếm hammer | BDD | PASS | PASS |
| 13 | Sắp xếp tên sản phẩm A-Z | AI Testing | PASS | PASS |
| 14 | Hiển thị thông báo danh sách sản phẩm rỗng | Network Mocking | PASS | FAIL |
| 15 | Giao diện khi API sản phẩm gặp lỗi | Network Mocking | PASS | PASS |
| 16 | Hiển thị thông tin chi tiết sản phẩm | Regression | PASS | PASS |
| 17 | Thay đổi số lượng sản phẩm | Regression | PASS | PASS |
| 18 | Kiểm tra tổng tiền giỏ hàng | Regression | PASS | FAIL |
| 19 | Sắp xếp giá tăng dần | Regression | PASS | PASS |
| 20 | Đăng nhập thành công | Regression | PASS | PASS |
| 21 | Kiểm tra email liên hệ không hợp lệ | Regression | PASS | PASS |
| 22 | Điều hướng về trang Home | Regression | PASS | FAIL |
| 23 | Kiểm tra danh sách Subject | Regression | PASS | FAIL |
| 24 | Sắp xếp giá giảm dần | Regression | PASS | PASS |
| 25 | Sắp xếp tên sản phẩm Z-A | Regression | PASS | PASS |
| 26 | Kiểm tra hiển thị logo | Regression | PASS | FAIL |
| 27 | Tìm kiếm sản phẩm pliers | Smoke | PASS | PASS |
| 28 | Thêm ba Claw Hammer vào giỏ hàng | Smoke | PASS | PASS |
| 29 | Đăng nhập không hợp lệ | Smoke | PASS | PASS |
| 30 | Gửi biểu mẫu liên hệ rỗng | Smoke | PASS | PASS |
| | **Tổng kết** | **30 test case** | **30/30 PASS** | **24 PASS, 6 FAIL** |

Kết quả trên được ghi nhận khi chạy toàn bộ bộ kiểm thử tại máy bằng Chromium.

Trong 6 test FAIL trên BUGGY, có 5 lỗi thực tế được ghi nhận trong BUG_REPORT.md. Test API tạo giỏ hàng trả về 404 không được tính vào số lỗi thực tế do chưa đủ căn cứ xác nhận lỗi nghiệp vụ.

## Sử dụng AI

Nhóm sử dụng ChatGPT để hỗ trợ xây dựng bài kiểm thử tự động, sau đó rà soát và cải thiện mã nguồn trước khi tích hợp vào bộ kiểm thử chính thức.

File kiểm thử: [test_ai_generated.py](tests/ui/test_ai_generated.py)

| AI viết gì | Hạn chế của bản AI viết | Cách sửa |
|---|---|---|
| Test kiểm tra sắp xếp tên sản phẩm từ A đến Z | Chưa xác nhận giá trị sắp xếp được chọn | Bổ sung assertion to_have_value("name,asc") |
| So sánh danh sách tên sản phẩm với danh sách đã sắp xếp | Danh sách rỗng hoặc chỉ có một sản phẩm vẫn có thể vượt qua assertion | Chờ sản phẩm thứ hai hiển thị và kiểm tra danh sách có ít nhất hai sản phẩm |

### Lịch sử commit

| Giai đoạn | Commit | Nội dung |
|---|---|---|
| Bản AI nguyên vẹn | `25995f0` | test: add original AI-generated product sorting test |
| Bản sau rà soát | `fd8654c` | test: improve AI-generated sorting test after review |

Bản AI ban đầu chạy thành công trên PROD nhưng còn nguy cơ false positive. Sau khi rà soát, nhóm bổ sung các assertion để tăng độ tin cậy của bài kiểm thử.

**Kết quả sau cải thiện:** Test PASS trên cả PROD và BUGGY.

AI đóng vai trò hỗ trợ viết mã. Người thực hiện chịu trách nhiệm kiểm tra locator, assertion, điều kiện chờ và kết quả kiểm thử.

## Quy trình làm việc nhóm

Nhóm sử dụng GitHub để quản lý mã nguồn theo từng giai đoạn. Các thay đổi được phát triển trên nhánh riêng, sau đó tạo Pull Request để kiểm tra, review và tích hợp vào nhánh `main`.

Dự án hướng đến việc duy trì mã nguồn dễ mở rộng, tái sử dụng Page Object, giảm sự phụ thuộc vào dữ liệu cố định và tăng tính ổn định của bộ kiểm thử.

---

**Repository:** [toolshop-automation-group1](https://github.com/huyhoang2k5/toolshop-automation-group1)

**Môn học:** Automation Testing

**Nhóm thực hiện:** Group HAH
