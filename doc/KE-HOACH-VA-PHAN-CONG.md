# KẾ HOẠCH DỰ ÁN, PHÂN CÔNG & QUY TRÌNH GIT — AI SMART EXPENSE (NHÓM 6)

Tài liệu này đáp ứng **Task 1 (Project Planning & Teamwork)** theo đề bài môn *Web Design and Development (CSB25022)*, phản ánh đúng tình hình triển khai thực tế của **Nhóm 6**.

---

## 1. Biên bản họp & phân công vai trò (Task 1a)

* **Hình thức trao đổi:** Thảo luận nhóm và chốt định hướng xây dựng ứng dụng quản lý chi tiêu cá nhân tích hợp AI nhập nhanh (**AI Smart Expense**).
* **Danh sách 4 thành viên & phân công thực tế:**

| Thành viên | Vai trò & phần việc thực tế | Ghi chú |
| :--- | :--- | :--- |
| **Tôn Thất Dương Đạt** | Phụ trách điều phối chính và triển khai cốt lõi: thiết kế luồng hệ thống, xây dựng giao diện đa trang & Tailwind (`public/`), backend API (`server.js`), tích hợp AI nhập nhanh (tin nhắn & hóa đơn), cấu hình môi trường/triển khai, kiểm thử (`npm test`) và tài liệu. | Đầu mối chính điều phối & thực thi |
| **Văn Lê Tiến Hùng** | Góp ý và đề xuất cách xây dựng web, luồng thao tác, định hướng giao diện/tính năng cho người dùng và tham gia rà soát/đánh giá dự án. | Đóng góp ý tưởng & phản biện UI/UX |
| **Nguyễn Hải Đăng** | *(Chưa cập nhật phần việc riêng trên tài liệu chung)* | Cần rà soát/bổ sung nếu có đóng góp riêng |
| **Phạm Minh Phúc** | Kiểm tra giao diện nhập liệu & luồng chức năng, lập bảng kiểm thử thủ công (`doc/TEST_REPORT.md`), chụp ảnh minh chứng responsive 3 kích thước (`375px`, `768px`, `1280px` tại `doc/responsive/`) và hoàn thiện báo cáo tự đánh giá 5 Sprint (`doc/TU-DANH-GIA-5-SPRINT.md`, `doc/TU-DANH-GIA-PHAM-MINH-PHUC.md`, `doc/BANG-TU-DANH-GIA-4-THANH-VIEN.md`). | Kiểm thử thủ công, responsive & tự đánh giá |

---

## 2. Kế hoạch triển khai & các mốc bàn giao (Task 1c — Milestones)

Dự án được triển khai trong khung thời gian **3 tuần**, chia thành các giai đoạn chính từ thiết kế đến hoàn thiện báo cáo:

| Giai đoạn | Mục tiêu & đầu ra chính | Trạng thái |
| :--- | :--- | :--- |
| **Giai đoạn 1: Khởi động & Wireframe** | Chốt đề tài **AI Smart Expense**, thống nhất cách xây dựng web, phác thảo bố cục màn hình và luồng nhập nhanh AI. | Hoàn thành |
| **Giai đoạn 2: Thiết kế kiến trúc, CSDL & API** | Chốt mô hình dữ liệu (ERD), quy ước dữ liệu danh mục/giao dịch, đặc tả các endpoint `/api/health`, `/api/ai/parse-text`, `/api/ai/parse-receipt`. | Hoàn thành |
| **Giai đoạn 3: Xây dựng Giao diện & Backend** | Hoàn thiện giao diện đa trang responsive với Tailwind trong `public/` (`index.html`, `history.html`, `about.html`), backend Node.js trong `server.js`, luồng bản nháp giao dịch và lưu trữ dữ liệu. | Hoàn thành |
| **Giai đoạn 4: Kiểm thử, Tối ưu & Peer Review** | Viết unit/integration test (`test/`), lập bảng kiểm thử thủ công (`doc/TEST_REPORT.md`), chụp ảnh responsive (`doc/responsive/`), cập nhật tối ưu/peer review (`doc/TOI-UU-VA-PEER-REVIEW.md`), tự đánh giá 5 Sprint (`doc/TU-DANH-GIA-5-SPRINT.md`) và hoàn thiện `README.md` + bộ tài liệu `doc/`. | Hoàn thành / Đang rà soát cuối trước hạn nộp |

---

## 3. Quy trình GitHub & quy ước Commit (Task 1d & 1e)

* **Kho mã nguồn:** [tonthatduongdat2006/quan-ly-chi-tieu](https://github.com/tonthatduongdat2006/quan-ly-chi-tieu)
* **Tổ chức thư mục:**
  * `public/` — Giao diện đa trang (HTML, CSS/Tailwind, JavaScript xử lý tương tác như `index.html`, `history.html`, `about.html`).
  * `server.js` — Máy chủ backend Node.js xử lý API, phục vụ trang tĩnh và gọi dịch vụ AI.
  * `test/` — Bộ kiểm thử tự động (`npm test`).
  * `doc/` — Hồ sơ dự án (`KE-HOACH-VA-PHAN-CONG.md`), báo cáo kiểm thử thủ công (`TEST_REPORT.md`), ảnh responsive (`responsive/`), tối ưu & peer review (`TOI-UU-VA-PEER-REVIEW.md`) và tự đánh giá 5 Sprint (`TU-DANH-GIA-5-SPRINT.md`).
* **Quy ước commit & theo dõi thay đổi:**
  * Các thay đổi được chia nhỏ theo từng mục đích rõ ràng (`feat:`, `fix:`, `docs:`, `test:`, `chore:`) và quản lý qua Issues/Pull Requests trên GitHub.
