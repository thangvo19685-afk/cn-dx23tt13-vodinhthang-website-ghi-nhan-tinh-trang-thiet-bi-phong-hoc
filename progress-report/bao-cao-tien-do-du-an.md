# BÁO CÁO TIẾN ĐỘ THỰC HIỆN ĐỒ ÁN

* **Tên đề tài:** Hệ thống Quản lý Phòng học và Thiết bị
* **Thời gian thực hiện:** 15/11/2026 – 05/01/2027
* **Ngày lập báo cáo:** 29/12/2026
* **Tình trạng chung:** Đã hoàn thành toàn bộ các phân hệ phần mềm; đang hoàn tất việc đồng bộ toàn bộ nội dung dự án lên GitHub, rà soát tài liệu và chuẩn bị nộp báo cáo chính thức vào ngày 05/01/2027 (đạt khoảng **92%** tổng khối lượng).

---

## 1. Bảng tổng hợp tiến độ chi tiết

| STT | Hạng mục công việc | Thời gian thực hiện | Tiến độ | Trạng thái | Ghi chú / Sản phẩm đầu ra |
| :---: | :--- | :---: | :---: | :---: | :--- |
| 1 | Khảo sát yêu cầu và xác định phạm vi đề tài | 15/11 – 18/11/2026 | 100% | Hoàn thành | Tài liệu đặc tả yêu cầu sơ bộ, xác định rõ các tác nhân (Admin, Nhân viên kỹ thuật, Giảng viên). |
| 2 | Phân tích yêu cầu và thiết kế cơ sở dữ liệu | 19/11 – 23/11/2026 | 100% | Hoàn thành | Sơ đồ ERD, lược đồ quan hệ cơ sở dữ liệu, từ điển dữ liệu và sơ đồ Use Case. |
| 3 | Xây dựng chức năng đăng nhập và phân quyền | 24/11 – 26/11/2026 | 100% | Hoàn thành | Xác thực người dùng, mã hóa mật khẩu, phân quyền truy cập theo vai trò (RBAC). |
| 4 | Xây dựng chức năng quản lý phòng học | 27/11 – 30/11/2026 | 100% | Hoàn thành | Thêm, sửa, xóa, tìm kiếm và lọc phòng học theo dãy nhà, sức chứa, trạng thái hoạt động. |
| 5 | Xây dựng chức năng quản lý thiết bị | 01/12 – 05/12/2026 | 100% | Hoàn thành | Quản lý danh mục thiết bị, gắn mã tài sản, gán thiết bị vào phòng học, theo dõi tình trạng sử dụng. |
| 6 | Xây dựng chức năng yêu cầu sửa chữa | 06/12 – 10/12/2026 | 100% | Hoàn thành | Cho phép báo hỏng, tạo phiếu yêu cầu sửa chữa, cập nhật tiến độ xử lý và lưu lịch sử bảo trì. |
| 7 | Xây dựng chức năng thống kê | 11/12 – 14/12/2026 | 100% | Hoàn thành | Biểu đồ và báo cáo số lượng thiết bị theo trạng thái, tần suất hỏng hóc và lượt sửa chữa. |
| 8 | Hoàn thiện chức năng sao lưu và khôi phục | 15/12 – 17/12/2026 | 100% | Hoàn thành | Xuất/nhập bản sao lưu cơ sở dữ liệu (Backup/Restore), đảm bảo an toàn dữ liệu hệ thống. |
| 9 | Kiểm thử các chức năng | 18/12 – 21/12/2026 | 100% | Hoàn thành | Đã chạy bộ test case cho từng module và kiểm thử tích hợp luồng nghiệp vụ chính. |
| 10 | Hoàn thiện giao diện và xử lý lỗi | 22/12 – 25/12/2026 | 100% | Hoàn thành | Tối ưu trải nghiệm người dùng (UI/UX), chuẩn hóa thông báo lỗi và validate dữ liệu đầu vào. |
| 11 | Cập nhật README.md và mã nguồn GitHub | 26/12 – 27/12/2026 | 100% | Hoàn thành | Đã làm sạch code, bổ sung hướng dẫn cài đặt, cấu hình môi trường và đẩy phiên bản ổn định lên GitHub. |
| 12 | **Cập nhật toàn bộ nội dung dự án lên GitHub** | **28/12 – 31/12/2026** | **60%** | **Đang thực hiện** | **Đồng bộ đầy đủ mã nguồn hoàn chỉnh, file CSDL mẫu, tài liệu hướng dẫn, sơ đồ thiết kế, slide và bản thảo báo cáo lên repository GitHub.** |
| 13 | Hoàn thiện báo cáo và chuẩn bị bảo vệ đồ án | 28/12 – 31/12/2026 | 80% | Đang thực hiện | Đã hoàn tất khung nội dung báo cáo quyển; đang rà soát slide thuyết trình và kịch bản demo. |
| 14 | Hoàn thiện bản cuối và nộp báo cáo đồ án | 01/01/2027 – 05/01/2027 | 0% | Chưa bắt đầu | Rà soát định dạng, in ấn/đóng quyển, xuất PDF và nộp báo cáo đồ án chính thức đúng hạn 05/01/2027. |

---

## 2. Tổng kết theo giai đoạn

* **Giai đoạn 1: Khởi động & Thiết kế (15/11 – 23/11/2026)** — *Hoàn thành 100%*
  Hoàn tất việc khảo sát nghiệp vụ quản lý phòng học – thiết bị thực tế, chốt phạm vi chức năng và thiết kế hoàn chỉnh cơ sở dữ liệu.
* **Giai đoạn 2: Phát triển chức năng cốt lõi (24/11 – 17/12/2026)** — *Hoàn thành 100%*
  Xây dựng đầy đủ 6 phân hệ chính gồm: Đăng nhập & phân quyền, Quản lý phòng học, Quản lý thiết bị, Yêu cầu sửa chữa, Thống kê và Sao lưu/Khôi phục dữ liệu.
* **Giai đoạn 3: Kiểm thử, tối ưu & đóng gói mã nguồn (18/12 – 27/12/2026)** — *Hoàn thành 100%*
  Đã hoàn tất kiểm thử, sửa lỗi giao diện, tối ưu UI/UX và viết tài liệu `README.md` cơ bản.
* **Giai đoạn 4: Tổng hợp GitHub, hoàn thiện tài liệu & nộp báo cáo (28/12/2026 – 05/01/2027)** — *Đang thực hiện*
  Tập trung cập nhật toàn bộ dữ liệu dự án lên GitHub trong những ngày cuối tháng 12, chỉnh sửa slide bảo vệ và hoàn tất thủ tục nộp quyển báo cáo cuối cùng vào ngày 05/01/2027.

---

## 3. Kế hoạch công việc còn lại (29/12/2026 – 05/01/2027)

1. **29/12 – 31/12/2026:**
   * Đẩy toàn bộ nội dung còn lại của dự án lên GitHub (gồm mã nguồn bản cuối, script/file CSDL mẫu, sơ đồ ERD/Use Case, file hướng dẫn sử dụng, slide và bản thảo báo cáo), sau đó kiểm tra lại việc clone và chạy thử từ repository.
   * Hoàn tất slide thuyết trình, tập dượt kịch bản demo trực tiếp các luồng nghiệp vụ trọng tâm (yêu cầu sửa chữa, thống kê, sao lưu – khôi phục).
2. **01/01 – 03/01/2027:**
   * Rà soát toàn bộ chính tả, định dạng, mục lục, danh mục hình ảnh/bảng biểu và bổ sung các chỉnh sửa cuối cùng (nếu có) theo góp ý của giảng viên hướng dẫn.
3. **04/01 – 05/01/2027:**
   * Xuất file PDF báo cáo, cập nhật bản PDF cuối lên GitHub (nếu cần), in ấn/đóng quyển và nộp báo cáo đồ án chính thức trước hạn **05/01/2027**.