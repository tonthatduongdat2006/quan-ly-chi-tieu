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

