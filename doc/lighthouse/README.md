# Google Lighthouse — AI Smart Expense (Nhóm 6) · Task 4(a)

Người phụ trách: **Văn Lê Tiến Hùng** · Nhánh: `docs/hung-wireframe-lighthouse`

Đo trên bản deploy: <https://quan-ly-chi-tieu-sooty.vercel.app/>

## Cách đo (Chrome DevTools)

1. Mở Chrome **cửa sổ ẩn danh** (tránh extension làm sai điểm), vào trang cần đo.
2. Với trang **cần đăng nhập** (`/index.html` sau khi đăng nhập, `/history.html`): đăng nhập trước, thiết lập số dư và thêm 2–3 khoản chi để trang có dữ liệu.
3. `F12` → tab **Lighthouse**.
   - Mode: **Navigation** · Device: **Mobile**.
   - Categories: tick đủ **Performance, Accessibility, Best Practices, SEO**.
   - Bấm biểu tượng ⚙ (Settings) → **BỎ CHỌN "Clear storage"**. Nếu không bỏ, Lighthouse xóa `localStorage` → mất phiên đăng nhập và dữ liệu, chỉ đo được màn Đăng nhập.
4. Bấm **Analyze page load**, đợi xong.
5. Lưu bằng chứng vào thư mục này:
   - Report: nút **⋮** góc trên report → **Save as HTML** (`.html`).
   - Ảnh: chụp vùng 4 vòng điểm kèm địa chỉ trang → `.png` cùng tên.

## Quy ước tên file

`<trang>-<trạng thái>-<thiết bị>.(html|png)` — ví dụ `index-dang-nhap-mobile.png`, `index-trang-chu-mobile.html`, `history-mobile.png`.

## Kết quả

Đo ngày **29/11/2026** trên bản deploy, Chrome DevTools › Lighthouse, Mode *Navigation*, Device *Mobile*, cửa sổ ẩn danh. Trang 2 và 3 đo khi đã đăng nhập, có số dư 5.000.000 đ và 3 khoản chi, **đã bỏ chọn "Clear storage"** (ảnh chụp trong report cho thấy đúng trạng thái đã đăng nhập).

| # | Trang | Trạng thái khi đo | Thiết bị | Perf. | A11y | Best Pr. | SEO | Report | Ảnh |
|---|---|---|---|:---:|:---:|:---:|:---:|---|---|
| 1 | `/index.html` | Chưa đăng nhập (màn Đăng nhập) | Mobile | 100 | 100 | 100 | 100 | [html](index-dang-nhap-mobile.html) | [png](index-dang-nhap-mobile.png) |
| 2 | `/index.html` | Đã đăng nhập (Trang chủ có dữ liệu) — *bỏ Clear storage* | Mobile | 100 | 100 | 100 | 100 | [html](index-trang-chu-mobile.html) | [png](index-trang-chu-mobile.png) |
| 3 | `/history.html` | Đã đăng nhập, 3 giao dịch — *bỏ Clear storage* | Mobile | 100 | **95** | 100 | 100 | [html](history-mobile.html) | [png](history-mobile.png) |
| 4 | `/about.html` | — | Mobile | 100 | **94** | 100 | 100 | [html](about-mobile.html) | [png](about-mobile.png) |
| 5 | `/contact.html` | — | Mobile | 100 | **94** | 100 | 100 | [html](contact-mobile.html) | [png](contact-mobile.png) |

- **Người đo:** Văn Lê Tiến Hùng · **Ngày đo:** 29/11/2026 · **Phiên bản Chrome:** 151.0.7922.76

## Vấn đề Lighthouse báo & hướng xử lý

Sửa code làm ở **nhánh/PR riêng** gắn Issue #7, rồi đo lại và lưu thêm ảnh với hậu tố `-sau` (ví dụ `history-mobile-sau.png`).

| Trang | Audit Lighthouse báo | Mức | Phần tử lỗi | Cách sửa | Issue / PR | Đo lại |
|---|---|---|---|---|---|---|
| `/history.html` | *Background and foreground colors do not have a sufficient contrast ratio* | ▲ Accessibility (−5) | Nút **"+ Thêm giao dịch"**: chữ trắng `text-sm` trên nền `bg-emerald-600` (≈ 3,8 : 1, chuẩn WCAG AA cần ≥ 4,5 : 1). Ảnh: [history-mobile-loi-tuong-phan.png](history-mobile-loi-tuong-phan.png) | Đổi `bg-emerald-600` → `bg-emerald-700` (≈ 5,5 : 1) và `hover:bg-emerald-700` → `hover:bg-emerald-800`, rồi `npm run build:css` | #7 · PR `fix/lighthouse-contrast` *(bổ sung số PR)* | ☐ |
| `/about.html` | Như trên *(đối chiếu report)* | ▲ Accessibility (−6) | Nút **"Về Trang chủ"** cùng class `bg-emerald-600` | Như trên | như trên | ☐ |
| `/contact.html` | Như trên *(đối chiếu report)* | ▲ Accessibility (−6) | Nút **"Gửi góp ý qua GitHub Issue"** cùng class `bg-emerald-600` | Như trên | như trên | ☐ |

Sau khi PR sửa được merge và Vercel deploy xong: đo lại 3 trang trên, lưu ảnh với hậu tố `-sau`, điền điểm mới vào cột *Đo lại*.
