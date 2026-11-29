# TỐI ƯU HIỆU NĂNG, LOGGING & UI/UX PEER REVIEW — AI SMART EXPENSE (NHÓM 6)

Tài liệu này tổng hợp kết quả kiểm tra tối ưu (**Task 4**) và quá trình đánh giá chéo UI/UX (**Task 5**) theo yêu cầu đồ án môn *Web Design and Development (CSB25022)*, cập nhật theo kiến trúc đa trang, bằng chứng kiểm thử/responsive và luồng cập nhật trên nhánh `main`.

---

## 1. Tối ưu Hiệu năng với Google Lighthouse (Task 4a)

### Các hạng mục tối ưu đã áp dụng trong mã nguồn

* **Tách trang & Tailwind CSS:** Website gồm 4 trang có URL riêng (`/index.html`, `/history.html`, `/about.html`, `/contact.html`). Tailwind được cài qua npm và biên dịch sẵn thành file CSS tĩnh (`public/css/`), không tải Tailwind CDN lúc chạy.
* **Nén ảnh hóa đơn trước khi gửi AI:** Trình duyệt thu nhỏ ảnh về tối đa 1400px (JPEG) trước khi gửi; backend từ chối ảnh lớn hơn 5MB.
* **SEO & Accessibility:** Mỗi trang có `title` và `meta description`; các nút chỉ có biểu tượng và các ô nhập có `aria-label`.
* **Responsive:** Ảnh chụp 3 kích thước Mobile (`375px`), Tablet (`768px`), Desktop (`1280px`) tại `doc/responsive/` (Phạm Minh Phúc).

### Kết quả đo Google Lighthouse

> **Chưa có số đo kèm bằng chứng.** Bảng điểm "trước/sau" ở phiên bản trước của tài liệu này không có report hoặc ảnh chụp đi kèm nên **đã được gỡ bỏ**.
> Việc đo do **Văn Lê Tiến Hùng** phụ trách (Issue #7): đo các trang chính trên bản deploy (`/index.html`, `/history.html`, `/about.html`, `/contact.html`); trang cần đăng nhập đo bằng Lighthouse trong DevTools và **bỏ chọn "Clear storage"**; lưu ảnh/report vào `doc/lighthouse/` và điền đúng số đo vào bảng dưới.

| Trang | Performance | Accessibility | Best Practices | SEO | Ảnh / report |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `/index.html` | | | | | |
| `/history.html` | | | | | |
| `/about.html` | | | | | |
| `/contact.html` | | | | | |

---

## 2. Thiết lập Tracking & Logging (Task 4b)

* **Backend Request & Error Logging:**
  * Mọi yêu cầu gọi API (`/api/health`, `/api/ai/parse-text`, `/api/ai/parse-receipt` và các route liên quan) được ghi log có cấu trúc qua `stdout` kèm thời gian, endpoint, mã trạng thái HTTP và mã lỗi chuẩn hóa (`ai_not_configured`, `ai_auth`, `ai_quota`, `rate_limited`, `receipt_unreadable`...).
  * Đảm bảo **bảo mật dữ liệu người dùng**: không ghi nội dung tin nhắn chi tiêu hay dữ liệu ảnh hóa đơn của người dùng vào log hệ thống.
* **Theo dõi truy cập (Analytics):** Google Analytics 4 (`G-L4X1JXCPK0`) ghi nhận lượt xem trang; minh chứng Realtime tại `doc/ga4-realtime.png`.
* **Thu lỗi tập trung (Sentry):** Backend dùng `@sentry/node` (PR #11, Issue #10). Khi biến môi trường `SENTRY_DSN` được cấu hình, lỗi máy chủ không lường trước được gửi lên Sentry; khi không có `SENTRY_DSN`, Sentry không hoạt động.
* **Chưa có:** bắt lỗi JavaScript phía trình duyệt (`window.onerror` / `unhandledrejection`) và theo dõi riêng từng thao tác trong ứng dụng.

---

## 3. UI/UX Peer Review & Evaluation (Task 5)

### 3.1. Góp ý cho các nhóm khác (Task 5a)

| Nhóm được review | Điểm mạnh ghi nhận | Gợi ý cải thiện (Usability, Aesthetics, User-Friendliness) |
| :--- | :--- | :--- |
| **Nhóm 2 — FocuSpace** | Giao diện pixel độc đáo, âm thanh Lo-fi và hiệu ứng không gian tạo cảm hứng tập trung tốt; tính năng kéo thả trực quan. | Nên tối ưu thời gian tải âm thanh ban đầu để giảm độ trễ khi mới vào phòng và bổ sung hướng dẫn ngắn cho người dùng mới. |
| **Nhóm 4 — PawPass** | Chủ đề chăm sóc thú cưng gần gũi, bố cục thẻ thông tin dễ nhìn, thao tác tra cứu nhanh. | Cần bổ sung phản hồi rõ ràng hơn khi lọc không có kết quả và kiểm tra lại điều hướng một số nút trên màn hình nhỏ. |

### 3.2. Tiếp nhận & xử lý góp ý từ các nhóm khác cho Nhóm 6 (Task 5b)

| Nội dung góp ý nhận được | Nguồn góp ý | Quyết định xử lý | Chi tiết điều chỉnh / Lý do |
| :--- | :--- | :--- | :--- |
| **Hiển thị rõ Điều khoản sử dụng và Chính sách quyền riêng tư, bắt buộc đồng ý trước khi tạo tài khoản** | Nhóm 2 (Peer Review UI/UX) — *cần bổ sung link issue/tin nhắn gốc* | **Đã thực hiện** | Form đăng ký trên `public/index.html` có checkbox đồng ý và liên kết mở nội dung Điều khoản & Chính sách; ảnh minh chứng trong `README.md` (mục Xử lý feedback). |
| **Tự đăng nhập và vào thẳng ứng dụng sau khi đăng ký thành công** | Nhóm 5 (Peer Review UI/UX) — *cần bổ sung link issue/tin nhắn gốc* | **Đã thực hiện** | Sau khi đăng ký, ứng dụng tự lưu phiên và chuyển vào Trang chủ, không bắt đăng nhập lại. |
| **Thêm nhập chi tiêu bằng giọng nói (Voice-to-Expense)** | Review chéo từ nhóm khác — *cần ghi rõ nhóm và link nguồn* | **Chưa triển khai (hướng phát triển)** | Trong thời gian đồ án, nhóm ưu tiên độ ổn định của luồng nhập thủ công và quét hóa đơn bằng AI. |

> Theo yêu cầu Task 5b, nguồn góp ý phải kiểm chứng được (link issue, file hoặc tin nhắn). Các dòng ghi *"cần bổ sung link"* sẽ được cập nhật khi có link gốc.

### 3.3. Góp ý nội bộ trong nhóm (không tính là góp ý từ nhóm khác)

| Nội dung | Người góp ý | Kết quả |
| :--- | :--- | :--- |
| Tinh gọn màn hình chính, tách thành nhiều trang | Văn Lê Tiến Hùng | Đã tách 4 trang có URL riêng, dùng Tailwind CSS cho các trang con (PR #8). |
| Cho người dùng kiểm tra, sửa dữ liệu AI trước khi lưu | Văn Lê Tiến Hùng | Quét hóa đơn tạo **bản nháp**, người dùng sửa rồi mới bấm lưu. |
| Bổ sung minh chứng kiểm thử và responsive | Phạm Minh Phúc | `doc/TEST_REPORT.md` và ảnh `doc/responsive/` (PR #4). | 
