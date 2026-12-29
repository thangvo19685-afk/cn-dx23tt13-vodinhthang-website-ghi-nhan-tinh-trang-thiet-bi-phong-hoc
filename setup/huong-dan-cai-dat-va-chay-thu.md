# Hướng dẫn cài đặt và chạy thử

* **Dự án:** Website ghi nhận tình trạng thiết bị phòng học
* **Repository:** `thangvo19685-afk/cn-dx23tt13-vodinhthang-website-ghi-nhan-tinh-trang-thiet-bi-phong-hoc`
* **Nhánh:** `main`
* **Báo cáo dữ liệu chạy thử:** `setup/du-lieu-chay-thu.md`
* **Cơ sở dữ liệu:** `instance/thietbi.db` (SQLite)

## 1. Yêu cầu môi trường

* **Hệ điều hành:** Windows (khuyến nghị PowerShell hoặc Terminal hỗ trợ UTF-8)
* **Ngôn ngữ & Framework:** Python 3.13, Flask
* **Cơ sở dữ liệu:** SQLite
* **Môi trường ảo:** `.venv` đặt tại thư mục gốc dự án

## 2. Tải mã nguồn

```powershell
git clone https://github.com/thangvo19685-afk/cn-dx23tt13-vodinhthang-website-ghi-nhan-tinh-trang-thiet-bi-phong-hoc.git
cd cn-dx23tt13-vodinhthang-website-ghi-nhan-tinh-trang-thiet-bi-phong-hoc
```

## 3. Tạo môi trường ảo và cài thư viện

Gọi trực tiếp `.\.venv\Scripts\python.exe` để tránh lỗi chính sách thực thi `Activate.ps1` trên PowerShell:

```powershell
$env:PYTHONUTF8 = "1"
$PY = ".\.venv\Scripts\python.exe"

if (-not (Test-Path $PY)) {
    python -m venv .venv
}

& $PY -m pip install --upgrade pip
& $PY -m pip install -r requirements.txt
```

## 4. Khởi tạo cơ sở dữ liệu và dữ liệu chạy thử

1. **Sao lưu tệp CSDL hiện có** trước khi nạp dữ liệu mẫu:

```powershell
Copy-Item ".\instance\thietbi.db" ".\instance\thietbi.db.bak" -Force
```

2. **Nạp dữ liệu mẫu** từ thư mục gốc dự án:

```powershell
& $PY .\seed_demo.py
```

3. **Đối chiếu số lượng bản ghi** theo `setup/du-lieu-chay-thu.md`:

| Bảng | Số bản ghi | Trạng thái |
|---|---:|---|
| `user` | 5 | Đã kiểm tra |
| `room` | 6 | Đã kiểm tra |
| `equipment` | 9 | Đã kiểm tra |
| `repair_request` | 6 | Đã kiểm tra |
| `equipment_storage` | 6 | Đã kiểm tra |

## 5. Khởi chạy ứng dụng

Từ thư mục gốc của dự án (nơi đặt `app.py`), chạy các lệnh sau:

```powershell
$env:PYTHONUTF8 = "1"
$env:FLASK_APP = "app.py"
$env:FLASK_DEBUG = "1"
& $PY -m flask run
```

Mở trình duyệt và truy cập: **`http://127.0.0.1:5000`**

## 6. Kiểm tra nhanh sau khi chạy

* **Đăng nhập & phân quyền:** Kiểm tra tài khoản trong bảng `user`.
* **Quản lý phòng học & thiết bị:** Kiểm tra danh sách và bộ lọc trên `room`, `equipment`.
* **Sửa chữa & kho thiết bị:** Tạo/cập nhật trạng thái ở `repair_request` và lịch sử `equipment_storage`.
* **Thống kê & Sao lưu/Khôi phục:** Xác nhận số liệu hiển thị khớp CSDL và thử xuất 1 bản sao lưu.

## 7. Lưu ý xử lý sự cố thường gặp

* **Lỗi chặn `Activate.ps1`:** Luôn dùng trực tiếp `.\.venv\Scripts\python.exe`.
* **Lỗi chữ tiếng Việt (`?`) trên báo cáo/Terminal:** Thiết lập `$env:PYTHONUTF8 = "1"` khi chạy và lưu tệp `.md` ở chuẩn **UTF-8**.
* **Lỗi ràng buộc `NOT NULL` khi seed dữ liệu:** Kiểm tra cấu trúc bảng bằng `PRAGMA table_info(<ten_bang>)` trước khi thêm bản ghi.
* **Trước khi commit lên GitHub:** Đảm bảo `.gitignore` đã loại trừ các tệp sao lưu tạm (`*.bak`, `*.bak_full`, `app.py.bak*`).