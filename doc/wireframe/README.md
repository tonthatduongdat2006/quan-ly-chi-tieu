# Wireframe — AI Smart Expense (Nhóm 6) · Task 1(b)

Người phụ trách: **Văn Lê Tiến Hùng** · Nhánh: `docs/hung-wireframe-lighthouse`

Wireframe low-fidelity (đen trắng, không màu thương hiệu) cho các màn chính của ứng dụng, vẽ bằng **draw.io**. Mỗi màn có ghi chú vàng mô tả hành vi tương tác, trạng thái lỗi và luồng chuyển màn.

## File trong thư mục

| File | Nội dung |
|---|---|
| [`wireframe-ai-smart-expense.drawio`](wireframe-ai-smart-expense.drawio) | File nguồn draw.io, **10 trang** (mỗi màn 1 trang). Mở bằng <https://app.diagrams.net> → *File › Open from › Device*, hoặc extension *Draw.io Integration* trong VS Code. |
| `png/*.png` | Ảnh xuất của từng màn (để xem nhanh trên GitHub). |
| `svg/*.svg` | Bản vector của cùng các màn. |
| [`gen_wireframe.py`](gen_wireframe.py) | Script sinh lại `.drawio` + SVG + PNG từ một mô tả bố cục duy nhất (`python3 doc/wireframe/gen_wireframe.py doc/wireframe`, cần `rsvg-convert`). Sửa trực tiếp trong draw.io cũng được; khi đó nhớ *File › Export as › PNG* để cập nhật ảnh. |

## Danh sách màn hình

| # | Màn | Kích thước | URL / vị trí trong app | Ảnh |
|---|---|---|---|---|
| 00 | Sơ đồ luồng màn hình | — | — | ![](png/00-so-do-luong-man-hinh.png) |
| 01 | Đăng nhập | Mobile 360 | `/index.html` (chưa đăng nhập) | [xem](png/01-dang-nhap.png) |
| 02 | Đăng ký (có ô đồng ý điều khoản) | Mobile 360 | `/index.html` | [xem](png/02-dang-ky.png) |
| 03 | Trang chủ — số dư, nút thêm chi/quét, khoản chi gần đây | Mobile 360 | `/index.html` | [xem](png/03-trang-chu.png) |
| 04 | Thiết lập số dư ban đầu (modal) | Mobile 360 | `/index.html` | [xem](png/04-thiet-lap-so-du.png) |
| 05 | Thêm khoản chi / thu | Mobile 360 | `/index.html` | [xem](png/05-them-khoan-chi-thu.png) |
| 06 | Quét hóa đơn AI → bản nháp → Xác nhận lưu | Mobile 360 | `/index.html` | [xem](png/06-quet-hoa-don-ai.png) |
| 07 | Cá nhân | Mobile 360 | `/index.html` | [xem](png/07-ca-nhan.png) |
| 08 | Lịch sử giao dịch (lọc, tìm, tổng thu/chi) | Desktop 1024 | `/history.html` | [xem](png/08-lich-su-desktop.png) |
| 09 | Giới thiệu & Liên hệ | Desktop 1024 | `/about.html`, `/contact.html` | [xem](png/09-gioi-thieu-lien-he-desktop.png) |

Đối chiếu với giao diện thật: ảnh chụp màn hình trong `doc/0*.png` và ảnh responsive trong `doc/responsive/`.

## Biên bản duyệt wireframe

> Phần này **nhóm tự điền** sau buổi duyệt. Không điền trước ngày họp thật.
> Cách có bằng chứng kiểm chứng được: mở 1 Issue *"[Task 1b] Duyệt wireframe các màn chính"* trên repo, đính link thư mục này; từng thành viên vào comment *"Đã xem, đồng ý"* hoặc góp ý cụ thể. Thời gian comment trên GitHub chính là dấu ngày duyệt.

- **Ngày duyệt:** ___/___/2026  ·  **Hình thức:** họp trực tiếp / Google Meet / Zalo (gạch bớt)
- **Issue duyệt:** #___
- **Phiên bản được duyệt:** commit `_______` trên nhánh `docs/hung-wireframe-lighthouse`

| Thành viên | Có mặt | Ý kiến | Đồng ý |
|---|:---:|---|:---:|
| Tôn Thất Dương Đạt | ☐ | | ☐ |
| Văn Lê Tiến Hùng | ☐ | | ☐ |
| Nguyễn Hải Đăng | ☐ | | ☐ |
| Phạm Minh Phúc | ☐ | | ☐ |

**Nội dung đã thống nhất / cần chỉnh sau buổi duyệt:**

1. …
2. …
