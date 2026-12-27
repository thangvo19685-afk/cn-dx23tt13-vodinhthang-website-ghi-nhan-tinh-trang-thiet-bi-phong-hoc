# cn-dx23tt13-vodinhthang-website-ghi-nhan-tinh-trang-thiet-bi-phong-hoc
Website ghi nhan tinh trang thiet bi phong hoc
# WEBSITE GHI NHẬN TÌNH TRẠNG THIẾT BỊ PHÒNG HỌC

## 1. Giới thiệu đề tài

Website ghi nhận tình trạng thiết bị phòng học là ứng dụng web được xây dựng nhằm hỗ trợ công tác quản lý phòng học, thiết bị giảng dạy và theo dõi tình trạng hoạt động của các thiết bị trong nhà trường.

Hệ thống hướng đến việc thay thế phương pháp ghi chép thủ công bằng hình thức quản lý tập trung trên nền tảng web. Qua đó, người dùng có thể tra cứu thiết bị, ghi nhận tình trạng hư hỏng, gửi yêu cầu sửa chữa và theo dõi quá trình xử lý.

Đề tài được thực hiện trong khuôn khổ đồ án chuyên ngành Công nghệ thông tin.

## 2. Mục tiêu đề tài

- Xây dựng website quản lý danh sách phòng học và thiết bị.
- Ghi nhận, cập nhật và theo dõi tình trạng hoạt động của thiết bị.
- Xây dựng chức năng đăng nhập và phân quyền người dùng.
- Hỗ trợ giáo viên gửi thông báo khi phát hiện thiết bị hư hỏng.
- Hỗ trợ nhân viên tiếp nhận và cập nhật tình trạng xử lý yêu cầu sửa chữa.
- Xây dựng chức năng tìm kiếm, lọc và thống kê thiết bị.
- Hỗ trợ sao lưu và khôi phục dữ liệu nhằm hạn chế nguy cơ mất dữ liệu.
- Xây dựng giao diện thân thiện, dễ sử dụng trên máy tính.

## 3. Công nghệ sử dụng

| Công nghệ | Mục đích |
|---|---|
| Python | Ngôn ngữ lập trình phía máy chủ |
| Flask | Xây dựng ứng dụng web |
| SQLite | Lưu trữ dữ liệu |
| Flask-SQLAlchemy | Làm việc với cơ sở dữ liệu thông qua ORM |
| Flask-Login | Quản lý phiên đăng nhập |
| Werkzeug Security | Băm và kiểm tra mật khẩu |
| HTML5 | Xây dựng cấu trúc trang web |
| CSS3 | Thiết kế giao diện |
| Bootstrap 5 | Xây dựng giao diện đáp ứng |
| Jinja2 | Kết xuất dữ liệu động trong HTML |
| Git, GitHub | Quản lý phiên bản và lưu trữ mã nguồn |

## 4. Đối tượng sử dụng và phân quyền

Hệ thống dự kiến có ba vai trò chính:

### 4.1. Quản trị viên (Admin)

- Quản lý tài khoản người dùng.
- Quản lý thông tin phòng học và thiết bị.
- Theo dõi các yêu cầu sửa chữa.
- Xem thông tin thống kê.
- Thực hiện các chức năng quản trị và sao lưu dữ liệu theo quyền được cấp.

### 4.2. Giáo viên (Teacher)

- Đăng nhập vào hệ thống.
- Tra cứu phòng học và thiết bị.
- Gửi yêu cầu báo hỏng thiết bị.
- Theo dõi trạng thái xử lý yêu cầu của mình.

### 4.3. Nhân viên (Staff)

- Tra cứu thông tin thiết bị.
- Cập nhật tình trạng thiết bị theo nhiệm vụ được giao.
- Tiếp nhận và cập nhật tiến độ xử lý yêu cầu sửa chữa.
- Phối hợp theo dõi các thiết bị cần bảo trì.

**Lưu ý:** Quyền thực tế của từng vai trò được xác định bởi mã nguồn `app.py` và các kiểm tra phân quyền tương ứng. Cần cập nhật nội dung này nếu cách phân quyền của hệ thống thay đổi.

## 5. Các chức năng chính

### 5.1. Quản lý tài khoản

- Đăng nhập và đăng xuất.
- Xác thực thông tin đăng nhập.
- Quản lý tên đăng nhập và thông tin người dùng theo quyền.
- Phân quyền theo vai trò.
- Bảo vệ mật khẩu bằng phương pháp băm.

### 5.2. Quản lý phòng học

- Hiển thị danh sách phòng học.
- Thêm phòng học mới.
- Chỉnh sửa thông tin phòng học.
- Xóa phòng học khi đáp ứng các điều kiện liên quan.
- Tra cứu danh sách thiết bị thuộc từng phòng.

### 5.3. Quản lý thiết bị

- Thêm thiết bị vào hệ thống.
- Chỉnh sửa thông tin thiết bị.
- Xem danh sách thiết bị.
- Phân loại thiết bị theo danh mục.
- Ghi nhận tình trạng hoạt động.
- Tìm kiếm theo tên thiết bị, phòng học, loại thiết bị hoặc trạng thái.

### 5.4. Quản lý yêu cầu sửa chữa

- Tạo yêu cầu báo hỏng thiết bị.
- Ghi nhận thông tin mô tả sự cố.
- Phân loại mức độ ưu tiên.
- Theo dõi trạng thái tiếp nhận và xử lý.
- Cập nhật kết quả xử lý theo quyền được cấp.

### 5.5. Thống kê

- Tổng hợp số lượng phòng học.
- Tổng hợp số lượng thiết bị.
- Thống kê thiết bị đang sử dụng.
- Thống kê thiết bị bị hỏng hoặc đang sửa chữa.
- Hỗ trợ theo dõi tình hình thiết bị thông qua giao diện tổng quan.

### 5.6. Sao lưu và khôi phục dữ liệu

- Tạo bản sao lưu cơ sở dữ liệu.
- Quản lý các bản sao lưu theo chức năng đã triển khai.
- Khôi phục dữ liệu từ bản sao lưu hợp lệ.
- Hạn chế quyền truy cập các chức năng sao lưu và khôi phục.

## 6. Cấu trúc thư mục dự án

# Hệ thống Quản lý Thiết bị Phòng học

Ứng dụng web xây dựng bằng **Python (Flask)** phục vụ quản lý phòng học, thiết bị, yêu cầu sửa chữa, kho thiết bị lưu trữ và phân quyền người dùng.

---

## Tính năng chính

### 1. Xác thực, tài khoản & phân quyền
- **Đăng nhập / Đăng xuất** (`login.html`): Quản lý phiên làm việc người dùng.
- **Quên mật khẩu & Đặt lại mật khẩu** (`forgot_password.html`, `reset_password.html`): Luồng khôi phục và cập nhật mật khẩu.
- **Hồ sơ cá nhân** (`user.html`): Xem và cập nhật thông tin tài khoản đang đăng nhập.
- **Quản lý người dùng** (`users.html`, `create_admin.py`): Quản trị danh sách tài khoản và khởi tạo tài khoản quản trị.
- **Trang thông báo lỗi** (`403.html`, `404.html`): Xử lý khi không đủ quyền truy cập hoặc đường dẫn không tồn tại.

### 2. Tổng quan & giao diện nền
- **Bảng điều khiển** (`dashboard.html`): Trang tổng hợp trạng thái hệ thống sau khi đăng nhập.
- **Khung giao diện chung** (`base.html`): Thanh điều hướng, bố cục dùng chung, hỗ trợ tiếng Việt UTF-8.

### 3. Quản lý phòng học
- **Danh sách phòng học** (`rooms.html`): Xem danh sách phòng và điều hướng thao tác chi tiết.
- **Thêm / Chỉnh sửa phòng học** (`room_form.html`): Tạo mới và cập nhật thông tin phòng học.

### 4. Quản lý thiết bị
- **Danh sách thiết bị** (`equipment.html`): Tra cứu và theo dõi tình trạng thiết bị theo phòng học.
- **Thêm / Chỉnh sửa thiết bị** (`equipment_form.html`): Nhập mới hoặc chỉnh sửa thông tin thiết bị.

### 5. Yêu cầu & cập nhật sửa chữa
- **Danh sách yêu cầu** (`requests.html`): Theo dõi các phiếu yêu cầu sửa chữa thiết bị.
- **Tạo yêu cầu sửa chữa** (`repair_request_form.html`): Gửi phiếu báo hỏng/yêu cầu sửa chữa.
- **Cập nhật xử lý sửa chữa** (`repair_update_form.html`): Cập nhật tiến độ, kết quả khắc phục và trạng thái phiếu.

### 6. Kho thiết bị lưu trữ
- **Quản lý kho lưu trữ** (`storage.html`): Theo dõi thiết bị hư hỏng đã thay thế/đưa vào kho, lọc theo trạng thái (ví dụ: *Chờ sửa lại*), ghi nhận thiết bị gốc/thay thế, lý do và thời gian cập nhật.

---

## Cấu trúc thư mục

```text
dx23tt13-vodinhthang-quan-ly-thiet-bi-phong-hoc/
├── instance/                  # Dữ liệu cục bộ / SQLite DB (không nên đưa lên GitHub)
├── templates/                 # Giao diện HTML (Jinja2)
│   ├── 403.html
│   ├── 404.html
│   ├── base.html
│   ├── dashboard.html
│   ├── equipment_form.html
│   ├── equipment.html
│   ├── forgot_password.html
│   ├── login.html
│   ├── repair_request_form.html
│   ├── repair_update_form.html
│   ├── requests.html
│   ├── reset_password.html
│   ├── room_form.html
│   ├── rooms.html
│   ├── storage.html
│   ├── user.html
│   └── users.html
├── _scan_flash.py             # Tiện ích rà soát thông báo flash
├── app.py                     # File khởi chạy chính, định tuyến & xử lý nghiệp vụ
├── check_db.py                # Kiểm tra kết nối và dữ liệu CSDL
├── create_admin.py            # Khởi tạo tài khoản quản trị (admin)
├── migrate.py                 # Di trú / cập nhật cấu trúc CSDL
├── models.py                  # Định nghĩa các bảng/model CSDL
└── requirements.txt           # Danh sách thư viện Python cần cài đặt

## 7. Yêu cầu hệ thống

- Hệ điều hành: Windows hoặc hệ điều hành có thể chạy Python.
- Python: Phiên bản tương thích với các thư viện trong dự án.
- pip: Công cụ cài đặt thư viện Python.
- Trình duyệt web hiện đại.
- Git: Sử dụng khi cần tải mã nguồn hoặc quản lý phiên bản.

## 8. Hướng dẫn cài đặt

### Bước 1. Tải mã nguồn từ GitHub

Mở Terminal hoặc Command Prompt và thực hiện:

```bash
git clone https://github.com/USERNAME/quan-ly-thiet-bi-phong-hoc.git
cd quan-ly-thiet-bi-phong-hoc
```

Thay `USERNAME` bằng tên tài khoản GitHub thực tế.

Nếu repository ở chế độ riêng tư, cần có quyền truy cập tương ứng.

### Bước 2. Tạo môi trường ảo

Trên Windows:

```bash
py -m venv .venv
.venv\Scripts\activate
```

### Bước 3. Cài đặt thư viện

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Nếu chưa có `requirements.txt`, cần tạo tệp này từ các thư viện mà ứng dụng thực tế sử dụng.

### Bước 4. Kiểm tra cấu hình

Kiểm tra các nội dung sau:

- Đường dẫn cơ sở dữ liệu SQLite.
- Khóa bí mật dùng cho phiên đăng nhập.
- Các biến môi trường cần thiết.
- Cấu hình thư mục lưu trữ bản sao lưu.
- Các chức năng khởi tạo cơ sở dữ liệu và tài khoản quản trị.

Không công khai mật khẩu quản trị hoặc khóa bí mật trong repository.

### Bước 5. Khởi tạo cơ sở dữ liệu

Thực hiện theo cơ chế khởi tạo cơ sở dữ liệu đã được định nghĩa trong dự án.

Nếu ứng dụng sử dụng `db.create_all()`, cần kiểm tra vị trí thực hiện lệnh và cấu hình ứng dụng trước khi chạy. Việc tạo bảng không tự động cập nhật đầy đủ cấu trúc của các bảng SQLite đã tồn tại.

Không xóa hoặc tạo lại cơ sở dữ liệu đang chứa dữ liệu cần giữ.

### Bước 6. Khởi chạy ứng dụng

```bash
python app.py
```

Khi ứng dụng khởi động thành công, mở trình duyệt và truy cập:

```text
http://127.0.0.1:5000/
```

Địa chỉ trên áp dụng khi ứng dụng chạy tại cổng 5000 trên máy tính hiện tại.

## 9. Hướng dẫn sử dụng

### 9.1. Đăng nhập

1. Mở website trên trình duyệt.
2. Nhập tên đăng nhập và mật khẩu hợp lệ.
3. Nhấn nút đăng nhập.
4. Hệ thống kiểm tra thông tin và chuyển người dùng đến trang phù hợp với quyền được cấp.

### 9.2. Quản lý phòng học và thiết bị

1. Mở chức năng quản lý phòng học.
2. Chọn phòng học cần tra cứu.
3. Xem danh sách thiết bị thuộc phòng.
4. Thêm hoặc cập nhật thiết bị nếu tài khoản có quyền.
5. Kiểm tra tình trạng hoạt động sau khi cập nhật.

### 9.3. Gửi yêu cầu báo hỏng

1. Đăng nhập bằng tài khoản được phép gửi yêu cầu.
2. Chọn chức năng yêu cầu sửa chữa.
3. Chọn thiết bị và nhập nội dung mô tả sự cố.
4. Chọn mức độ ưu tiên nếu chức năng hỗ trợ.
5. Gửi yêu cầu và theo dõi trạng thái xử lý.

### 9.4. Xử lý yêu cầu sửa chữa

1. Đăng nhập bằng tài khoản được cấp quyền xử lý.
2. Mở danh sách yêu cầu.
3. Xem nội dung và mức độ ưu tiên.
4. Cập nhật trạng thái xử lý.
5. Ghi nhận kết quả sau khi hoàn tất.

### 9.5. Sao lưu và khôi phục

Chỉ người dùng được cấp quyền mới được thực hiện chức năng này. Trước khi khôi phục dữ liệu, cần kiểm tra tính hợp lệ của bản sao lưu và bảo đảm có phương án khôi phục nếu xảy ra lỗi.

## 10. Kiểm thử hệ thống

Các trường hợp cần kiểm thử trước khi nghiệm thu:

| STT | Trường hợp kiểm thử | Kết quả mong đợi |
|---|---|---|
| 1 | Đăng nhập với thông tin hợp lệ | Đăng nhập thành công |
| 2 | Đăng nhập với mật khẩu sai | Hiển thị thông báo phù hợp |
| 3 | Truy cập chức năng không có quyền | Bị từ chối truy cập |
| 4 | Thêm phòng học hợp lệ | Dữ liệu được lưu |
| 5 | Thêm thiết bị hợp lệ | Thiết bị xuất hiện trong danh sách |
| 6 | Tìm kiếm thiết bị | Hiển thị kết quả phù hợp |
| 7 | Gửi yêu cầu báo hỏng | Yêu cầu được ghi nhận |
| 8 | Cập nhật trạng thái sửa chữa | Trạng thái được cập nhật |
| 9 | Xem thống kê | Số liệu phù hợp với dữ liệu |
| 10 | Sao lưu và khôi phục dữ liệu | Dữ liệu được phục hồi đúng |

Bảng trên là danh sách kiểm thử dự kiến. Cần bổ sung kết quả thực tế, ngày kiểm thử và ghi chú lỗi sau mỗi lần chạy.

## 11. Bảo mật và quản lý mã nguồn

- Không lưu mật khẩu người dùng dưới dạng văn bản thuần.
- Không đưa tệp `.env`, khóa bí mật hoặc dữ liệu cá nhân thật lên GitHub.
- Không tải thư mục `.venv/` và `__pycache__/` lên repository.
- Kiểm tra quyền ở phía máy chủ đối với các chức năng nhạy cảm.
- Chỉ sử dụng dữ liệu mẫu khi công khai mã nguồn.
- Kiểm tra bản sao lưu trước khi thực hiện khôi phục.
- Sử dụng Git để theo dõi các lần thay đổi mã nguồn.
- Không sử dụng máy chủ phát triển Flask làm máy chủ triển khai chính thức.

## 12. Tiến độ thực hiện đồ án

Tiến độ được cập nhật theo tình trạng thực tế của dự án.

- [ ] Khảo sát yêu cầu và xác định phạm vi đề tài.
- [ ] Phân tích yêu cầu và thiết kế cơ sở dữ liệu.
- [ ] Xây dựng chức năng đăng nhập và phân quyền.
- [ ] Xây dựng chức năng quản lý phòng học.
- [ ] Xây dựng chức năng quản lý thiết bị.
- [ ] Xây dựng chức năng yêu cầu sửa chữa.
- [ ] Xây dựng chức năng thống kê.
- [ ] Hoàn thiện chức năng sao lưu và khôi phục.
- [ ] Kiểm thử các chức năng.
- [ ] Hoàn thiện giao diện và xử lý lỗi.
- [ ] Cập nhật README.md và mã nguồn GitHub.
- [ ] Hoàn thiện báo cáo và chuẩn bị bảo vệ đồ án.

Đánh dấu hoàn thành từng mục sau khi chức năng đã được triển khai và kiểm tra.

## 13. Hướng phát triển

- Bổ sung lịch sử thay đổi tình trạng thiết bị.
- Nâng cao khả năng thống kê và xuất báo cáo.
- Cải thiện khả năng sử dụng trên thiết bị di động.
- Hoàn thiện nhật ký hoạt động và kiểm soát truy cập.
- Bổ sung kiểm thử tự động.
- Nghiên cứu triển khai hệ thống trên máy chủ nội bộ hoặc nền tảng phù hợp.

## 14. Thông tin đề tài

- **Tên đề tài:** Website ghi nhận tình trạng thiết bị phòng học.
- **Lĩnh vực:** Công nghệ thông tin.
- **Mục đích:** Phục vụ học tập, nghiên cứu và thực hiện đồ án chuyên ngành.
- **Repository:** Bổ sung đường dẫn GitHub thực tế tại đây.
- **Tác giả:** Bổ sung họ tên sinh viên.
- **Giảng viên hướng dẫn:** Bổ sung theo thông tin chính thức của đồ án.

## 15. Lịch sử cập nhật

| Phiên bản | Nội dung cập nhật |
|---|---|
| 1.0.0 | Xây dựng nội dung README.md ban đầu |
| 1.0.1 | Cập nhật cấu trúc dự án và hướng dẫn cài đặt |
| 1.0.2 | Cập nhật chức năng phân quyền và kiểm thử |
| 1.0.3 | Cập nhật kết quả hoàn thiện trước ngày báo cáo |

Các phiên bản trên là mẫu tham khảo. Cập nhật lịch sử theo những thay đổi thực tế của mã nguồn.

---

README.md cần được cập nhật liên tục trong quá trình thực hiện đồ án. Thông tin về chức năng, cấu trúc, cài đặt và kiểm thử phải phản ánh đúng phiên bản mã nguồn được lưu trữ trên GitHub.
