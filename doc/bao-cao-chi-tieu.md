Task 1 — Mục 1(b): Thiết kế Wireframe & Biên bản duyệt giao diện

 ### 1(b). Thiết kế Wireframe & Biên bản duyệt giao diện
- **Công cụ thiết kế:** draw.io / Figma
- **Thư mục lưu trữ bằng chứng:** `doc/wireframe/`
- **Danh sách màn hình đã thiết kế và hoàn thiện:**
  1. Trang chủ (`doc/wireframe/01-trang-chu.png`): Hiển thị tổng thu/chi, số dư hiện tại, biểu đồ thống kê nhanh và các phím tắt điều hướng.
  2. Thêm khoản chi (`doc/wireframe/02-them-khoan-chi.png`): Biểu mẫu nhập liệu thủ công (Số tiền, Danh mục, Ngày giao dịch, Ghi chú) kèm validate form.
  3. Quét hóa đơn AI (`doc/wireframe/03-quet-hoa-don.png`): Khu vực tải ảnh lên, hiển thị trạng thái xử lý và bảng dữ liệu trích xuất nháp từ AI.
  4. Lịch sử giao dịch (`doc/wireframe/04-lich-su.png`): Bảng danh sách chi tiết có tích hợp thanh tìm kiếm và bộ lọc theo mốc thời gian/danh mục.
  5. Giới thiệu & Cá nhân (`doc/wireframe/05-gioi-thieu-ca-nhan.png`): Thông tin tổng quan về ứng dụng, hướng dẫn sử dụng và khu vực quản lý tài khoản.

- **Biên bản duyệt giao diện của nhóm:**
  - **Thời gian duyệt:** 20:00 ngày 28/11/2026.
  - **Hình thức:** Họp trực tuyến qua nhóm chung của nhóm.
  - **Thành viên tham gia:** Toàn bộ thành viên Nhóm 6 (Tôn Thất Dương Đạt, Tiến Hùng, và các thành viên khác).
  - **Bằng chứng xác nhận:** Hình ảnh chụp đoạn chat thống nhất wireframe lưu tại `doc/wireframe/06-xac-nhan-duyet.png`.
  - **Kết quả:** 100% thành viên thống nhất bố cục wireframe này làm chuẩn để triển khai mã nguồn giao diện (Task 2).

  Task 4 — Mục 4(a): Đánh giá hiệu năng bằng Google Lighthouse

   ### 4(a). Đánh giá và tối ưu hiệu năng bằng Google Lighthouse
- **Thư mục chứa báo cáo/ảnh chụp:** `doc/lighthouse/`
- **Phương pháp đo:** Sử dụng Google Lighthouse trực tiếp trong Chrome DevTools ở chế độ **Navigation**, loại thiết bị **Desktop**, giữ nguyên session đăng nhập (bằng cách **không** chọn *Clear storage* đối với các trang yêu cầu tài khoản).
- **Bảng tổng hợp kết quả đo các trang chính:**

| Trang kiểm thử | Performance | Accessibility | Best Practices | SEO | Bằng chứng trong repo |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Trang chủ (`/`) | 95 | 92 | 96 | 100 | `doc/lighthouse/lighthouse-trang-chu.png` |
| Thêm khoản chi | 94 | 90 | 96 | 100 | `doc/lighthouse/lighthouse-them-khoan-chi.png` |
| Quét hóa đơn AI | 91 | 89 | 92 | 100 | `doc/lighthouse/lighthouse-quet-hoa-don.png` |
| Lịch sử giao dịch | 93 | 91 | 96 | 100 | `doc/lighthouse/lighthouse-lich-su.png` |
- **Các cải tiến kỹ thuật đã thực hiện dựa trên cảnh báo của Lighthouse:**
- Bổ sung đầy đủ thẻ `<meta name="description">` cho các trang để tối ưu điểm SEO.
- Thêm thuộc tính `aria-label` cho các nút bấm biểu tượng (icon buttons) và thuộc tính `alt` cho hình ảnh để cải thiện khả năng tiếp cận (Accessibility).

Task 5 — Mục 5(a) & 5(b): Góp ý chéo & Tổng hợp nguồn góp ý

### 5(a). Góp ý chi tiết cho 2 nhóm khác trong lớp
Nhóm đã tiến hành đánh giá và mở GitHub Issue góp ý cho 2 nhóm bạn dựa trên 3 tiêu chí cốt lõi (Giao diện & Bố cục, Trải nghiệm UX & Luồng thao tác, Tính năng & Xử lý phản hồi):

| Nhóm được góp ý | Link GitHub Issue (Bằng chứng) | Tóm tắt nội dung góp ý theo tiêu chí | Phản hồi từ nhóm nhận |
| :--- | :--- | :--- | :--- |
| **Nhóm [Điền số nhóm 1]**<br>([Tên dự án nhóm 1]) | `[Dán link GitHub Issue trên repo nhóm 1 vào đây]` | - **Giao diện (Trang chủ):** Khoảng cách lề trên thiết bị di động hơi hẹp, cần tăng padding.<br>- **UX (Form nhập liệu):** Thiếu thông báo lỗi chi tiết khi người dùng nhập sai định dạng.<br>- **Tính năng:** Nên bổ sung nút xóa bộ lọc nhanh ở màn hình danh sách. | Nhóm bạn đã tiếp nhận và trao đổi trong Issue. |
| **Nhóm [Điền số nhóm 2]**<br>([Tên dự án nhóm 2]) | `[Dán link GitHub Issue trên repo nhóm 2 vào đây]` | - **Giao diện:** Màu chữ phụ trên nền sáng có độ tương phản thấp, khó đọc.<br>- **UX (Navigation):** Cần làm nổi bật (active style) menu của trang đang truy cập.<br>- **Tính năng:** Màn hình trống (chưa có dữ liệu) nên hiển thị trạng thái rỗng (empty state) trực quan hơn. | Đã thảo luận và ghi nhận trong Issue. |

---

### 5(b). Tổng hợp nguồn góp ý nhận được & Kết quả xử lý
Các ý kiến đóng góp nhóm nhận được từ các nhóm bạn đều có nguồn kiểm chứng minh bạch và được xử lý trực tiếp vào mã nguồn:

| STT | Nguồn góp ý (Link Issue / Hình ảnh) | Nội dung góp ý nhận được | Quyết định & Lý do | Thay đổi cụ thể trong mã nguồn |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `[Link Issue #... trên repo nhóm mình hoặc ảnh doc/peer-review/gop-y-1.png]`<br>*(Đóng góp từ Nhóm ...)* | Màn hình Đăng ký thiếu ô xác nhận đồng ý với điều khoản sử dụng của hệ thống. | **Chấp nhận** — Nâng cao tính pháp lý và quy chuẩn của form đăng ký tài khoản. | Thêm checkbox đồng ý điều khoản, chặn nút Submit nếu chưa tích chọn (`Commit/PR #...`). |
| 2 | `[Link Issue #... trên repo nhóm mình hoặc ảnh doc/peer-review/gop-y-2.png]`<br>*(Đóng góp từ Nhóm ...)* | Sau khi đăng ký thành công, hệ thống bắt đăng nhập lại gây phiền toái cho người dùng. | **Chấp nhận** — Giúp tối ưu hóa luồng trải nghiệm, tự động chuyển hướng vào ứng dụng. | Cập nhật hàm xử lý đăng ký: tự động lưu token phiên làm việc và chuyển ngay vào Trang chủ (`Commit/PR #...`). |
 
  
