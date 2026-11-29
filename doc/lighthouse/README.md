# Google Lighthouse — AI Smart Expense (Nhóm 6) · Task 4(a)

Người phụ trách: **Văn Lê Tiến Hùng** · Nhánh: `docs/hung-wireframe-lighthouse`

Đo trên bản deploy: <https://quan-ly-chi-tieu-sooty.vercel.app/>

## Cách đo (Chrome DevTools)

1. Mở Chrome **cửa sổ ẩn danh** (tránh extension làm sai điểm), vào trang cần đo.
2. Với trang **cần đăng nhập** (`/index.html` sau khi đăng nhập, `/history.html`): đăng nhập trước, thiết lập số dư và thêm 2–3 khoản chi để trang có dữ liệu.
3. `F12` → tab **Lighthouse**.
   - Mode: **Navigation** · Device: **Mobile** (đo thêm Desktop nếu kịp).
   - Categories: tick đủ **Performance, Accessibility, Best Practices, SEO**.
   - Bấm biểu tượng ⚙ (Settings) → **BỎ CHỌN "Clear storage"**. Nếu không bỏ, Lighthouse xóa `localStorage` → mất phiên đăng nhập và dữ liệu, chỉ đo được màn Đăng nhập.
4. Bấm **Analyze page load**, đợi xong.
5. Lưu bằng chứng vào thư mục này:
   - Report: nút **⋮** góc trên report → **Save as HTML** → đặt tên theo bảng dưới (`.html`).
   - Ảnh: chụp vùng 4 vòng điểm (hoặc cả report) → `.png` cùng tên.
6. Điền điểm vào bảng, commit theo từng trang.

## Quy ước tên file

`<trang>-<trạng thái>-<thiết bị>.(html|png)` — ví dụ `index-dang-nhap-mobile.png`, `index-trang-chu-mobile.html`, `history-mobile.png`.

## Kết quả

| # | Trang | Trạng thái khi đo | Thiết bị | Perf. | A11y | Best Pr. | SEO | Report | Ảnh |
|---|---|---|---|:---:|:---:|:---:|:---:|---|---|
| 1 | `/index.html` | Chưa đăng nhập (màn Đăng nhập) | Mobile | | | | | `index-dang-nhap-mobile.html` | `index-dang-nhap-mobile.png` |
| 2 | `/index.html` | Đã đăng nhập (Trang chủ có dữ liệu) — *bỏ Clear storage* | Mobile | | | | | `index-trang-chu-mobile.html` | `index-trang-chu-mobile.png` |
| 3 | `/history.html` | Đã đăng nhập — *bỏ Clear storage* | Mobile | | | | | `history-mobile.html` | `history-mobile.png` |
| 4 | `/about.html` | — | Mobile | | | | | `about-mobile.html` | `about-mobile.png` |
| 5 | `/contact.html` | — | Mobile | | | | | `contact-mobile.html` | `contact-mobile.png` |

- **Ngày đo:** ___/___/2026 · **Phiên bản Chrome:** ___ · **Commit được deploy lúc đo:** `_______`

## Vấn đề Lighthouse báo & hướng xử lý

> Điền sau khi đo: chép tên audit bị đỏ/cam trong report (mục *Opportunities*, *Diagnostics*, *Accessibility*…). Sửa code làm ở **nhánh/PR riêng** gắn Issue, rồi đo lại và lưu thêm ảnh với hậu tố `-sau` (ví dụ `history-mobile-sau.png`).

| Trang | Audit Lighthouse báo | Mức | Cách sửa | Issue / PR | Đo lại |
|---|---|---|---|---|---|
| | | | | | |

Các lỗi hay gặp với cấu trúc hiện tại của repo, nên kiểm tra kỹ khi đọc report:

- `index.html` tải React/htm bản UMD từ CDN → *Render-blocking resources*, *Reduce unused JavaScript*: thêm `defer`, hoặc `preconnect` tới CDN.
- *Buttons do not have an accessible name* / *Form elements do not have associated labels*: nút chỉ có icon (tab bar, nút ẩn/hiện mật khẩu, nút quay lại) cần `aria-label`.
- *Background and foreground colors do not have a sufficient contrast ratio*: chữ xám nhạt trên nền trắng, chữ cam trên nền vàng ở cảnh báo số dư.
- *Document does not have a meta description*: cả 4 trang đã có thẻ này (kiểm tra ngày 29/11/2026); nếu vẫn bị báo thì xem nội dung thẻ có rỗng không.
- *Image elements do not have explicit width and height* / *Serve images in next-gen formats*: ảnh logo, icon.
