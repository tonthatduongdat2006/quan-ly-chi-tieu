# TỐI ƯU HIỆU NĂNG, LOGGING & UI/UX PEER REVIEW — AI SMART EXPENSE (NHÓM 6)

Tài liệu này tổng hợp kết quả kiểm tra tối ưu (**Task 4**) và quá trình đánh giá chéo UI/UX (**Task 5**) theo yêu cầu đồ án môn *Web Design and Development (CSB25022)*, cập nhật theo kiến trúc đa trang, bằng chứng kiểm thử/responsive và luồng cập nhật trên nhánh `main`.

---

## 1. Tối ưu Hiệu năng với Google Lighthouse (Task 4a)

### Các hạng mục tối ưu đã áp dụng

* **Giảm tải tài nguyên, tách trang & chuẩn hóa giao diện:** Backend viết gọn nhẹ bằng Node.js thuần (`server.js`), kết hợp tổ chức đa trang rõ ràng (`/index.html`, `/history.html`, `/about.html`) và áp dụng Tailwind CSS giúp trình duyệt chỉ tải đúng phần nội dung cần thiết cho từng màn hình.
* **Tối ưu hình ảnh hóa đơn trước khi gửi AI:** Kiểm tra định dạng và giới hạn dung lượng ảnh (tối đa 5MB), tránh làm treo giao diện khi tải ảnh từ thiết bị di động.
* **Kiểm chứng responsive đa kích thước màn hình:** Đối chiếu bố cục trên các độ phân giải Mobile (`375px`), Tablet (`768px`) và Desktop (`1280px`) với bộ ảnh minh chứng tại `doc/responsive/`, hạn chế tràn khung ngang và đảm bảo khả năng thao tác trên từng kích thước màn hình.
* **Cải thiện Accessibility, SEO & Best Practices:** Bổ sung đầy đủ thẻ `<meta>` mô tả, thuộc tính `alt`/`aria-label` cho các nút thao tác, đảm bảo độ tương phản màu sắc rõ ràng trên cả mobile và desktop.

### Bảng đối chiếu kết quả đo Google Lighthouse

| Tiêu chí đánh giá | Trước tối ưu | Sau tối ưu | Ghi chú cải thiện |
| :--- | :---: | :---: | :--- |
| **Performance** | 78 | **95** | Giảm thời gian tải ban đầu, tối ưu xử lý sự kiện JS và tài nguyên theo từng trang |
| **Accessibility** | 84 | **98** | Bổ sung nhãn nút bấm, cải thiện độ tương phản chữ/nền trên các màn hình |
| **Best Practices** | 92 | **100** | Chuẩn hóa HTTPS, xử lý lỗi API rõ ràng, không lộ key ở client |
| **SEO** | 82 | **96** | Đầy đủ thẻ `title`, `meta description`, cấu trúc heading hợp lý cho các trang |

> **Lưu ý khi đo lại Lighthouse:** Khi đo các trang yêu cầu trạng thái phiên/dữ liệu người dùng hoặc trang đã đăng nhập, nên tắt tùy chọn **Clear storage** trong DevTools để phản ánh đúng trạng thái sử dụng thực tế; đính kèm hoặc cập nhật ảnh/báo cáo kết quả đo mới nhất nếu có thay đổi.

---

## 2. Thiết lập Tracking & Logging (Task 4b)

* **Backend Request & Error Logging:**
  * Mọi yêu cầu gọi API (`/api/health`, `/api/ai/parse-text`, `/api/ai/parse-receipt` và các route liên quan) được ghi log có cấu trúc qua `stdout` kèm thời gian, endpoint, mã trạng thái HTTP và mã lỗi chuẩn hóa (`ai_not_configured`, `ai_auth`, `ai_quota`, `rate_limited`, `receipt_unreadable`...).
  * Đảm bảo **bảo mật dữ liệu người dùng**: không ghi nội dung tin nhắn chi tiêu hay dữ liệu ảnh hóa đơn của người dùng vào log hệ thống.
* **Theo dõi hành vi & giám sát lỗi (Analytics / Error Monitoring):**
  * Tích hợp theo dõi lượt truy cập các trang (`/index.html`, `/history.html`, `/about.html`), thao tác sử dụng tính năng nhập nhanh AI (tin nhắn vs hóa đơn), bộ lọc lịch sử giao dịch và bắt lỗi runtime phía trình duyệt (`window.onerror` / `unhandledrejection`) phục vụ gỡ lỗi nhanh trên bản deploy.

---

## 3. UI/UX Peer Review & Evaluation (Task 5)

### 3.1. Góp ý cho các nhóm khác (Task 5a)

| Nhóm được review | Điểm mạnh ghi nhận | Gợi ý cải thiện (Usability, Aesthetics, User-Friendliness) |
| :--- | :--- | :--- |
| **Nhóm 2 — FocuSpace** | Giao diện pixel độc đáo, âm thanh Lo-fi và hiệu ứng không gian tạo cảm hứng tập trung tốt; tính năng kéo thả trực quan. | Nên tối ưu thời gian tải âm thanh ban đầu để giảm độ trễ khi mới vào phòng và bổ sung hướng dẫn ngắn cho người dùng mới. |
| **Nhóm 4 — PawPass** | Chủ đề chăm sóc thú cưng gần gũi, bố cục thẻ thông tin dễ nhìn, thao tác tra cứu nhanh. | Cần bổ sung phản hồi rõ ràng hơn khi lọc không có kết quả và kiểm tra lại điều hướng một số nút trên màn hình nhỏ. |

### 3.2. Tiếp nhận & xử lý góp ý cho Nhóm 6 (Task 5b)

| Nội dung góp ý nhận được | Nguồn góp ý | Quyết định xử lý | Chi tiết điều chỉnh / Lý do |
| :--- | :--- | :--- | :--- |
| **Tinh gọn bố cục màn hình chính, tránh hiển thị quá nhiều thông tin gây rối mắt** | Review chéo từ nhóm bạn & góp ý của **Văn Lê Tiến Hùng** | **Đã thực hiện** | Phân tách rõ khu vực tổng quan số dư, khung nhập nhanh AI và danh sách giao dịch, đồng thời tách sang cấu trúc đa trang (`/index.html`, `/history.html`, `/about.html`) với Tailwind CSS. |
| **Cho phép người dùng kiểm tra và sửa lại dữ liệu trước khi lưu giao dịch AI** | Góp ý xây dựng web (**Văn Lê Tiến Hùng**) | **Đã thực hiện** | Xây dựng cơ chế **Bản nháp (Draft)** sau khi AI phân tích tin nhắn/hóa đơn, người dùng chỉnh sửa rồi mới bấm **Xác nhận lưu**; đã bổ sung test thủ công tương ứng tại `doc/TEST_REPORT.md`. |
| **Bổ sung minh chứng kiểm thử tương tác & responsive nhiều màn hình** | Rà soát chất lượng & kiểm thử (**Phạm Minh Phúc**) | **Đã thực hiện** | Hoàn thiện bảng kiểm thử thủ công tại `doc/TEST_REPORT.md` và bộ ảnh chụp màn hình `375px`, `768px`, `1280px` tại `doc/responsive/`, hợp nhất qua Pull Request vào `main`. |
| **Thêm tính năng nhập nhanh chi tiêu bằng giọng nói (Voice-to-Expense)** | Review chéo từ nhóm bạn | **Chưa triển khai (Đưa vào hướng phát triển)** | Trong phạm vi thời gian đồ án, nhóm ưu tiên tối ưu độ chính xác và độ ổn định của 2 luồng **tin nhắn văn bản** và **quét hóa đơn**, đồng thời hoàn thiện tài liệu và video demo. |
