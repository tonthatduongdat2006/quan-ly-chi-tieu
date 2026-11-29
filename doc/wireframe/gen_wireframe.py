"""Sinh wireframe low-fi cho AI Smart Expense.

Một mô tả bố cục -> 2 đầu ra:
  * file .drawio nhiều trang (mở/sửa được trên app.diagrams.net)
  * ảnh SVG + PNG cho từng màn (render bằng rsvg-convert)
Dùng: python3 gen_wireframe.py <thư-mục-đích>
"""
import html, os, subprocess, sys, zlib, base64, urllib.parse

OUT = sys.argv[1]
os.makedirs(os.path.join(OUT, "png"), exist_ok=True)
os.makedirs(os.path.join(OUT, "svg"), exist_ok=True)

GRAY = {"frame": "#FFFFFF", "line": "#9E9E9E", "fill": "#F2F2F2",
        "dark": "#616161", "text": "#212121", "muted": "#757575",
        "note": "#FFF8C4", "noteline": "#D6B656"}

# ---------- primitive ----------
# kind: box | text | btn | btn2 | input | img | circle | note | line
def E(kind, x, y, w, h, label="", **kw):
    return dict(kind=kind, x=x, y=y, w=w, h=h, label=label, **kw)

MW, MH = 360, 740  # mobile frame


def mobile_shell(title, active, back=False):
    els = [E("box", 0, 0, MW, MH, fill=GRAY["frame"], stroke=GRAY["dark"], r=18),
           E("text", 16, 10, 200, 22, "AI Smart Expense", bold=True, align="left", size=12),
           E("text", 196, 10, 150, 22, "Trang chủ · Lịch sử · Giới thiệu · Liên hệ", size=8, align="right", color=GRAY["muted"]),
           E("line", 0, 38, MW, 0)]
    if title:
        if back:
            els.append(E("text", 16, 50, 24, 28, "‹", size=20, bold=True))
            els.append(E("text", 40, 50, 260, 28, title, size=17, bold=True, align="left"))
        else:
            els.append(E("text", 16, 50, 300, 28, title, size=19, bold=True, align="left"))
    # bottom tab bar
    els.append(E("line", 0, MH - 64, MW, 0))
    tabs = [("Trang chủ", 20), ("Quét hóa đơn", 200), ("Cá nhân", 280)]
    for name, x in tabs:
        bold = (name == active)
        els.append(E("circle", x + 22, MH - 56, 18, 18, ""))
        els.append(E("text", x - 4, MH - 34, 72, 16, name + (" ●" if bold else ""), size=9, bold=bold))
    els.append(E("btn", 152, MH - 62, 44, 40, "+", size=20, r=12))
    return els


def card(x, y, w, h, **kw):
    return E("box", x, y, w, h, fill="#FFFFFF", stroke=GRAY["line"], r=12, **kw)


def field(x, y, w, label, ph):
    return [E("text", x, y, w, 16, label, size=10, align="left", bold=True),
            E("input", x, y + 18, w, 34, ph)]


# ---------- screens ----------
S = []

# 01 Đăng nhập
s = mobile_shell(None, None)[:4]
s += [E("img", 150, 80, 60, 60, "Logo"),
      E("text", 30, 150, 300, 26, "AI Smart Expense", size=18, bold=True),
      E("text", 30, 176, 300, 18, "Đăng nhập để tiếp tục", size=11, color=GRAY["muted"])]
s += field(30, 214, 300, "Email", "ban@email.com")
s += field(30, 276, 300, "Mật khẩu", "Nhập mật khẩu                                  [hiện]")
s += [E("btn", 30, 344, 300, 40, "Đăng nhập"),
      E("text", 30, 394, 300, 16, "Giới thiệu   ·   Liên hệ", size=10, color=GRAY["muted"]),
      E("text", 30, 414, 300, 16, "Chưa có tài khoản?  [Đăng ký]", size=11),
      E("note", 30, 470, 300, 110, "Ghi chú:\n• Sai email/mật khẩu → báo lỗi ngay dưới form\n• Nút [hiện] hiện/ẩn mật khẩu\n• Enter chuyển sang ô kế tiếp\n• Đăng nhập xong → Trang chủ (03)")]
S.append(("01-dang-nhap", "01 · Đăng nhập", MW, MH, s))

# 02 Đăng ký
s = mobile_shell(None, None)[:4]
s += [E("img", 150, 60, 50, 50, "Logo"),
      E("text", 30, 114, 300, 24, "Tạo tài khoản mới", size=17, bold=True)]
s += field(30, 150, 300, "Họ và tên", "Nguyễn Văn A")
s += field(30, 210, 300, "Email", "ban@email.com")
s += field(30, 270, 300, "Mật khẩu", "Ít nhất 6 ký tự                                 [hiện]")
s += [E("box", 30, 336, 14, 14, "", fill="#FFFFFF", stroke=GRAY["dark"], r=2),
      E("text", 50, 332, 280, 22, "Tôi đồng ý với [Điều khoản sử dụng] và [Chính sách quyền riêng tư]", size=9, align="left"),
      E("btn", 30, 366, 300, 40, "Tạo tài khoản"),
      E("text", 30, 416, 300, 16, "Đã có tài khoản?  [Đăng nhập]", size=11),
      E("note", 30, 460, 300, 110, "Ghi chú:\n• Chưa tick điều khoản → nút bị chặn, báo lỗi\n• Bấm link điều khoản → mở modal nội dung\n• Đăng ký thành công → tự đăng nhập,\n  vào thẳng Trang chủ (góp ý Nhóm 5)")]
S.append(("02-dang-ky", "02 · Đăng ký tài khoản", MW, MH, s))

# 03 Trang chủ
s = mobile_shell("Trang chủ", "Trang chủ")
s += [E("box", 16, 88, 328, 96, "", fill="#BDBDBD", stroke=GRAY["dark"], r=14),
      E("text", 30, 96, 300, 18, "Số dư khả dụng", size=11, align="left"),
      E("text", 30, 116, 300, 34, "0 đ", size=26, bold=True, align="left"),
      E("text", 30, 154, 300, 18, "Chưa thiết lập số dư ban đầu", size=10, align="left"),
      card(16, 196, 328, 104),
      E("box", 30, 208, 300, 38, "⚠ Vui lòng thiết lập số dư ban đầu trước khi thêm khoản chi.", fill=GRAY["note"], stroke=GRAY["noteline"], r=8, size=10),
      E("btn", 30, 254, 300, 36, "Thiết lập số dư ban đầu"),
      card(16, 312, 328, 58),
      E("btn", 26, 322, 150, 38, "Thêm khoản chi"),
      E("btn2", 184, 322, 150, 38, "Quét hóa đơn"),
      card(16, 382, 328, 58),
      E("text", 30, 388, 300, 18, "Chi tiêu tháng 11/2026", size=10, align="left", color=GRAY["muted"]),
      E("text", 30, 408, 300, 26, "0 đ", size=18, bold=True, align="left"),
      card(16, 452, 328, 150),
      E("text", 30, 460, 200, 20, "Khoản chi gần đây", size=13, bold=True, align="left"),
      E("text", 250, 460, 84, 20, "[Xem tất cả]", size=10, align="right")]
for i in range(3):
    y = 490 + i * 36
    s += [E("circle", 30, y + 4, 24, 24, ""),
          E("text", 62, y, 170, 16, "Danh mục · ghi chú", size=10, align="left"),
          E("text", 62, y + 15, 170, 14, "dd/mm/yyyy", size=8, align="left", color=GRAY["muted"]),
          E("text", 230, y + 4, 104, 18, "− 45.000 đ", size=11, bold=True, align="right")]
S.append(("03-trang-chu", "03 · Trang chủ (Dashboard)", MW, MH, s))

# 04 Thiết lập số dư (modal)
s = mobile_shell("Trang chủ", "Trang chủ")
s += [E("box", 0, 39, MW, MH - 103, "", fill="#9E9E9E", stroke="none", r=0, opacity=0.55),
      E("box", 24, 200, 312, 260, "", fill="#FFFFFF", stroke=GRAY["dark"], r=14),
      E("text", 40, 214, 280, 24, "Thiết lập số dư ban đầu", size=15, bold=True, align="left"),
      E("text", 40, 240, 280, 30, "Nhập số tiền bạn đang có (VND). Có thể sửa\ntrước khi tạo khoản chi đầu tiên.", size=9, align="left", color=GRAY["muted"])]
s += field(40, 278, 280, "Số dư ban đầu", "0                                                          đ")
s += [E("text", 40, 334, 280, 16, "⚠ Chỉ nhận số nguyên ≥ 0", size=9, align="left", color=GRAY["muted"]),
      E("btn2", 40, 400, 130, 38, "Hủy"),
      E("btn", 190, 400, 130, 38, "Lưu số dư"),
      E("note", 24, 476, 312, 80, "Ghi chú:\n• Lưu xong → thẻ Số dư cập nhật, ẩn cảnh báo\n• Sau khoản chi đầu tiên → khóa, chỉ xem")]
S.append(("04-thiet-lap-so-du", "04 · Thiết lập số dư ban đầu (modal)", MW, MH, s))

# 05 Thêm khoản chi / thu
s = mobile_shell("Thêm khoản chi", None, back=True)
s += [E("box", 16, 88, 328, 36, "", fill=GRAY["fill"], stroke=GRAY["line"], r=10),
      E("btn", 20, 92, 158, 28, "Chi tiêu", size=11, r=8),
      E("text", 182, 92, 158, 28, "Thu nhập", size=11)]
s += field(16, 136, 328, "Số tiền", "0                                                                   ₫")
s += [E("text", 16, 196, 200, 16, "Danh mục", size=10, bold=True, align="left")]
cats = ["Ăn uống", "Di chuyển", "Mua sắm", "Hóa đơn", "Giải trí", "Học tập", "Sức khỏe", "Khác"]
for i, c in enumerate(cats):
    x = 16 + (i % 4) * 84
    y = 216 + (i // 4) * 62
    s += [E("box", x, y, 76, 54, "", fill="#FFFFFF", stroke=GRAY["line"], r=10),
          E("circle", x + 26, y + 6, 24, 24, ""),
          E("text", x, y + 32, 76, 16, c, size=9)]
s += field(16, 346, 328, "Ghi chú", "Ví dụ: Ăn trưa")
s += field(16, 406, 328, "Ngày", "29/11/2026                                                  [lịch]")
s += [E("btn", 16, 474, 328, 42, "Lưu khoản chi"),
      E("note", 16, 528, 328, 120, "Ghi chú:\n• Tab Thu nhập: danh mục Lương, Làm thêm,\n  Thưởng, Khác; nút đổi thành “Lưu khoản thu”\n• Số tiền trống/≤0 → báo lỗi tại ô\n• Chưa thiết lập số dư / chi > số dư → thông báo,\n  không lưu\n• Lưu thành công → toast + về Trang chủ")]
S.append(("05-them-khoan-chi-thu", "05 · Thêm khoản chi / thu", MW, MH, s))

# 06 Quét hóa đơn
s = mobile_shell("Quét hóa đơn", "Quét hóa đơn", back=True)
s += [E("box", 16, 88, 328, 30, "⚠ Kiểm tra lại kết quả AI trước khi lưu", fill=GRAY["note"], stroke=GRAY["noteline"], r=8, size=10),
      E("img", 16, 128, 328, 170, "Vùng xem trước ảnh hóa đơn\n(Chưa có ảnh hóa đơn)"),
      E("btn2", 16, 308, 158, 38, "⬆ Tải ảnh hóa đơn", size=11),
      E("btn", 186, 308, 158, 38, "Phân tích AI", size=11),
      card(16, 358, 328, 230),
      E("text", 30, 366, 300, 20, "Bản nháp từ AI (sửa được)", size=12, bold=True, align="left")]
s += field(30, 390, 145, "Cửa hàng", "Tên cửa hàng")
s += field(185, 390, 145, "Ngày", "dd/mm/yyyy")
s += field(30, 446, 145, "Tổng tiền", "0 đ")
s += field(185, 446, 145, "Danh mục", "Chọn ▾")
s += [E("btn2", 30, 540, 145, 36, "Hủy bản nháp", size=11),
      E("btn", 185, 540, 145, 36, "Xác nhận lưu", size=11),
      E("note", 16, 598, 328, 66, "Ghi chú: đang phân tích → spinner, khóa nút; AI lỗi /\nảnh mờ → báo lỗi, gợi ý nhập tay. Ô AI không đọc\nđược để trống + viền cảnh báo. Chỉ lưu khi bấm Xác nhận.", size=9)]
S.append(("06-quet-hoa-don-ai", "06 · Quét hóa đơn AI → bản nháp", MW, MH, s))

# 07 Cá nhân
s = mobile_shell(None, "Cá nhân")
s += [E("circle", 152, 56, 56, 56, "D"),
      E("text", 30, 118, 300, 20, "Tên người dùng", size=14, bold=True),
      E("text", 30, 138, 300, 16, "email@gmail.com", size=10, color=GRAY["muted"])]
rows = ["Số dư ban đầu: 10.000.000 đ                  ▸",
        "Lịch sử giao dịch                                   ▸",
        "Giao diện tối                                     [  ○]"]
for i, r in enumerate(rows):
    s.append(E("box", 16, 170 + i * 46, 328, 40, r, fill="#FFFFFF", stroke=GRAY["line"], r=10, size=11, align="left"))
s += [E("btn2", 16, 314, 104, 34, "Lịch sử chi tiết", size=9),
      E("btn2", 128, 314, 104, 34, "Giới thiệu", size=9),
      E("btn2", 240, 314, 104, 34, "Liên hệ", size=9),
      E("btn2", 16, 356, 328, 34, "Chuyển đổi tài khoản", size=11),
      E("btn2", 16, 398, 328, 34, "Xóa dữ liệu hiện tại", size=11),
      E("btn", 16, 440, 328, 38, "Đăng xuất", fill="#424242"),
      E("note", 16, 494, 328, 70, "Ghi chú:\n• Xóa dữ liệu / Đăng xuất → hộp thoại xác nhận\n• Lịch sử chi tiết → /history.html (08)")]
S.append(("07-ca-nhan", "07 · Cá nhân", MW, MH, s))

# 08 Lịch sử (desktop)
DW, DH = 1024, 680
def desk_shell(active):
    els = [E("box", 0, 0, DW, DH, fill=GRAY["frame"], stroke=GRAY["dark"], r=8),
           E("box", 0, 0, DW, 28, "", fill=GRAY["fill"], stroke=GRAY["line"], r=0),
           E("text", 12, 4, 400, 20, "●  ●  ●     quan-ly-chi-tieu.vercel.app", size=10, align="left", color=GRAY["muted"]),
           E("text", 32, 40, 300, 28, "AI Smart Expense", size=15, bold=True, align="left")]
    x = 580
    for n in ["Trang chủ", "Lịch sử", "Giới thiệu", "Liên hệ"]:
        if n == active:
            els.append(E("btn", x, 40, 96, 28, n, size=11, r=8))
        else:
            els.append(E("text", x, 40, 96, 28, n, size=11))
        x += 104
    els.append(E("line", 0, 80, DW, 0))
    return els

s = desk_shell("Lịch sử")
s += [E("text", 192, 96, 400, 30, "Lịch sử giao dịch", size=22, bold=True, align="left"),
      card(192, 136, 640, 90)]
s += field(208, 146, 200, "Loại giao dịch", "Tất cả ▾")
s += field(424, 146, 392, "Tìm theo danh mục hoặc ghi chú", "Ví dụ: Ăn uống, Di chuyển, hóa đơn...")
for i, (t, v) in enumerate([("Tổng thu", "+ 0 đ"), ("Tổng chi", "− 0 đ"), ("Số giao dịch", "0")]):
    x = 192 + i * 216
    s += [card(x, 240, 208, 70),
          E("text", x + 14, 248, 180, 18, t, size=11, align="left", color=GRAY["muted"]),
          E("text", x + 14, 270, 180, 28, v, size=18, bold=True, align="left")]
s += [card(192, 324, 640, 300),
      E("text", 208, 334, 300, 22, "Danh sách giao dịch", size=14, bold=True, align="left"),
      E("box", 208, 362, 608, 26, "Ngày          |   Loại   |   Danh mục   |   Ghi chú                         |        Số tiền", fill=GRAY["fill"], stroke=GRAY["line"], r=0, size=10, align="left")]
for i in range(5):
    s.append(E("box", 208, 388 + i * 40, 608, 40, "dd/mm/yyyy   |   Chi      |   Ăn uống     |   Ghi chú ...                         |   − 45.000 đ", fill="#FFFFFF", stroke=GRAY["line"], r=0, size=10, align="left"))
s += [E("note", 846, 136, 166, 190, "Ghi chú:\n• Chỉ hiện giao dịch\n  của tài khoản đang\n  đăng nhập\n• Lọc/tìm cập nhật\n  ngay khi gõ\n• Không có kết quả →\n  “Không tìm thấy\n  giao dịch phù hợp”\n• Mobile: bảng →\n  danh sách thẻ", size=9)]
S.append(("08-lich-su-desktop", "08 · Lịch sử giao dịch (/history.html, desktop)", DW, DH, s))

# 09 Giới thiệu + Liên hệ (desktop)
s = desk_shell("Giới thiệu")
s += [E("text", 192, 96, 640, 30, "Giới thiệu AI Smart Expense", size=22, bold=True, align="left"),
      E("text", 192, 128, 640, 36, "Mô tả ngắn mục đích ứng dụng: ghi chép chi tiêu nhanh, quét hóa đơn bằng AI, theo dõi số dư.", size=11, align="left", color=GRAY["muted"])]
for i, t in enumerate(["Ghi chép & Quét hóa đơn", "Theo dõi lịch sử"]):
    x = 192 + i * 328
    s += [card(x, 176, 312, 120), E("circle", x + 16, 192, 32, 32, ""),
          E("text", x + 60, 194, 240, 26, t, size=13, bold=True, align="left"),
          E("text", x + 16, 234, 280, 50, "Đoạn mô tả tính năng\n(2–3 dòng)", size=10, align="left", color=GRAY["muted"])]
s += [card(192, 310, 640, 110),
      E("text", 208, 320, 400, 24, "Thông tin dự án", size=15, bold=True, align="left"),
      E("text", 208, 348, 600, 64, "Môn học · Lớp · Nhóm 6 · Link GitHub · Công nghệ sử dụng", size=10, align="left", color=GRAY["muted"]),
      E("text", 192, 440, 640, 26, "/contact.html — Liên hệ (cùng khung)", size=14, bold=True, align="left"),
      card(192, 472, 312, 150), E("text", 208, 482, 280, 22, "Nhóm 6", size=14, bold=True, align="left"),
      E("text", 208, 508, 280, 100, "• Tôn Thất Dương Đạt\n• Văn Lê Tiến Hùng\n• Nguyễn Hải Đăng\n• Phạm Minh Phúc", size=10, align="left"),
      card(520, 472, 312, 150), E("text", 536, 482, 280, 22, "Góp ý / báo lỗi", size=14, bold=True, align="left"),
      E("text", 536, 510, 280, 50, "Gửi qua GitHub Issues của repo", size=10, align="left", color=GRAY["muted"]),
      E("btn", 536, 570, 200, 36, "Mở GitHub Issues ↗", size=11)]
S.append(("09-gioi-thieu-lien-he-desktop", "09 · Giới thiệu & Liên hệ (desktop)", DW, DH, s))

# 10 Sơ đồ luồng màn hình
FW, FH = 1024, 560
nodes = {
    "01": (40, 220, "01 Đăng nhập"), "02": (40, 340, "02 Đăng ký"),
    "03": (300, 220, "03 Trang chủ"), "04": (300, 70, "04 Thiết lập số dư"),
    "05": (580, 90, "05 Thêm khoản chi/thu"), "06": (580, 220, "06 Quét hóa đơn AI"),
    "07": (580, 350, "07 Cá nhân"), "08": (830, 350, "08 Lịch sử"),
    "09": (830, 460, "09 Giới thiệu / Liên hệ"),
}
s = [E("box", 0, 0, FW, FH, fill="#FFFFFF", stroke=GRAY["dark"], r=8),
     E("text", 20, 14, 600, 26, "Sơ đồ luồng màn hình (Screen flow)", size=17, bold=True, align="left")]
for k, (x, y, t) in nodes.items():
    s.append(E("box", x, y, 170, 50, t, fill=GRAY["fill"], stroke=GRAY["dark"], r=10, size=12, bold=True, id="n" + k))
edges = [("01", "03", "đăng nhập"), ("02", "03", "đăng ký → tự đăng nhập"), ("01", "02", ""),
         ("03", "04", "chưa có số dư"), ("03", "05", "+ / Thêm khoản chi"), ("03", "06", "Quét hóa đơn"),
         ("03", "07", "tab Cá nhân"), ("07", "08", "Lịch sử chi tiết"), ("07", "09", "")]
for a, b, lab in edges:
    s.append(E("edge", 0, 0, 0, 0, lab, src="n" + a, dst="n" + b))
s.append(E("note", 40, 430, 480, 110, "Ghi chú:\n• Mọi trang có thanh điều hướng\n  Trang chủ · Lịch sử · Giới thiệu · Liên hệ\n• Bottom tab (mobile): Trang chủ,\n  +, Quét hóa đơn, Cá nhân\n• AI chỉ tạo bản nháp; dữ liệu chỉ\n  được lưu khi người dùng xác nhận\n• 05 Lưu / 06 Xác nhận lưu → quay về 03", size=10))
S.append(("00-so-do-luong-man-hinh", "00 · Sơ đồ luồng màn hình", FW, FH, s))

# ---------- render SVG ----------
def esc(t):
    return html.escape(t, quote=True)


def svg_text(x, y, w, h, label, size=12, bold=False, align="center", color=None):
    lines = label.split("\n")
    lh = size * 1.3
    total = lh * len(lines)
    y0 = y + (h - total) / 2 + size
    if align == "left":
        ax, anchor = x + 6, "start"
    elif align == "right":
        ax, anchor = x + w - 6, "end"
    else:
        ax, anchor = x + w / 2, "middle"
    out = []
    for i, ln in enumerate(lines):
        out.append(f'<text x="{ax}" y="{y0 + i*lh:.1f}" font-family="Inter, DejaVu Sans, sans-serif" '
                   f'font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" '
                   f'fill="{color or GRAY["text"]}" xml:space="preserve">{esc(ln)}</text>')
    return "".join(out)


def center(e):
    return e["x"] + e["w"] / 2, e["y"] + e["h"] / 2


def to_svg(W, H, els, title):
    pad, th = 20, 34
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W+2*pad}" height="{H+2*pad+th}" viewBox="0 0 {W+2*pad} {H+2*pad+th}">',
         f'<rect width="100%" height="100%" fill="#FAFAFA"/>',
         svg_text(pad, 6, W, 26, title, size=14, bold=True, align="left", color="#424242"),
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#424242"/></marker></defs>',
         f'<g transform="translate({pad},{pad+th})">']
    ids = {e["id"]: e for e in els if "id" in e}
    for e in els:
        k, x, y, w, h, lab = e["kind"], e["x"], e["y"], e["w"], e["h"], e["label"]
        size = e.get("size", 12)
        if k == "edge":
            a, b = ids[e["src"]], ids[e["dst"]]
            (ax, ay), (bx, by) = center(a), center(b)
            # clip to box border
            def clip(cx, cy, tx, ty, box):
                dx, dy = tx - cx, ty - cy
                sx = (box["w"] / 2) / abs(dx) if dx else 1e9
                sy = (box["h"] / 2) / abs(dy) if dy else 1e9
                s_ = min(sx, sy)
                return cx + dx * s_, cy + dy * s_
            x1, y1 = clip(ax, ay, bx, by, a)
            x2, y2 = clip(bx, by, ax, ay, b)
            o.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#424242" stroke-width="1.4" marker-end="url(#ar)"/>')
            if lab:
                mx, my = (x1 + x2) / 2, (y1 + y2) / 2
                if abs(y2 - y1) < 20:
                    my -= 14
                o.append(f'<rect x="{mx-len(lab)*2.8-3:.1f}" y="{my-9:.1f}" width="{len(lab)*5.6+6:.1f}" height="16" fill="#FFFFFF" opacity="0.9"/>')
                o.append(svg_text(mx - 100, my - 10, 200, 18, lab, size=10, color=GRAY["dark"]))
            continue
        if k == "line":
            o.append(f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y}" stroke="{GRAY["line"]}" stroke-width="1"/>')
            continue
        if k == "text":
            o.append(svg_text(x, y, w, h, lab, size, e.get("bold", False), e.get("align", "center"), e.get("color")))
            continue
        r = e.get("r", 8)
        fill, stroke, tcol, dash = e.get("fill"), e.get("stroke", GRAY["line"]), GRAY["text"], ""
        if k == "btn":
            fill, stroke, tcol = e.get("fill", "#616161"), "#424242", "#FFFFFF"
        elif k == "btn2":
            fill, stroke = "#FFFFFF", GRAY["dark"]
        elif k == "input":
            fill, stroke, tcol = "#FFFFFF", GRAY["line"], GRAY["muted"]
        elif k == "img":
            fill, stroke, dash, tcol = GRAY["fill"], GRAY["line"], ' stroke-dasharray="5,4"', GRAY["muted"]
        elif k == "note":
            fill, stroke, r = GRAY["note"], GRAY["noteline"], 4
        if k == "circle":
            o.append(f'<ellipse cx="{x+w/2}" cy="{y+h/2}" rx="{w/2}" ry="{h/2}" fill="{GRAY["fill"]}" stroke="{GRAY["dark"]}"/>')
        else:
            op = f' opacity="{e["opacity"]}"' if "opacity" in e else ""
            st = "none" if stroke == "none" else stroke
            o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill or "#FFFFFF"}" stroke="{st}" stroke-width="1.2"{dash}{op}/>')
            if k == "img":
                o.append(f'<line x1="{x}" y1="{y}" x2="{x+w}" y2="{y+h}" stroke="{GRAY["line"]}" stroke-dasharray="4,4"/>'
                         f'<line x1="{x+w}" y1="{y}" x2="{x}" y2="{y+h}" stroke="{GRAY["line"]}" stroke-dasharray="4,4"/>')
        if lab:
            al = "left" if k in ("input", "note") else e.get("align", "center")
            sz = size if k != "note" else e.get("size", 10)
            if k == "note":
                o.append(svg_text(x + 4, y + 4, w - 8, h - 8, lab, sz, False, "left", "#5D4E00"))
            else:
                o.append(svg_text(x, y, w, h, lab, sz, e.get("bold", k in ("btn",)), al, tcol))
    o.append("</g></svg>")
    return "\n".join(o)


# ---------- render draw.io ----------
def dio_style(e):
    k = e["kind"]
    base = "whiteSpace=wrap;html=1;"
    size = e.get("size", 12)
    al = e.get("align", "center")
    al_s = f"align={al};spacingLeft=6;spacingRight=6;"
    if k == "text":
        return base + f"text;strokeColor=none;fillColor=none;verticalAlign=middle;fontSize={size};fontStyle={1 if e.get('bold') else 0};fontColor={e.get('color', GRAY['text'])};" + al_s
    if k == "line":
        return "line;strokeWidth=1;html=1;strokeColor=#9E9E9E;"
    if k == "circle":
        return base + f"ellipse;fillColor={GRAY['fill']};strokeColor={GRAY['dark']};fontSize={size};"
    if k == "btn":
        return base + f"rounded=1;arcSize=20;fillColor={e.get('fill', '#616161')};strokeColor=#424242;fontColor=#FFFFFF;fontStyle=1;fontSize={size};"
    if k == "btn2":
        return base + f"rounded=1;arcSize=20;fillColor=#FFFFFF;strokeColor={GRAY['dark']};fontSize={size};"
    if k == "input":
        return base + f"rounded=1;arcSize=15;fillColor=#FFFFFF;strokeColor={GRAY['line']};fontColor={GRAY['muted']};align=left;spacingLeft=8;fontSize={size};"
    if k == "img":
        return base + f"shape=mxgraph.mockup.graphics.simpleIcon;fillColor={GRAY['fill']};strokeColor={GRAY['line']};dashed=1;fontColor={GRAY['muted']};fontSize={size};"
    if k == "note":
        return base + f"shape=note;size=12;fillColor={GRAY['note']};strokeColor={GRAY['noteline']};align=left;verticalAlign=top;spacingLeft=6;spacingTop=4;fontSize={e.get('size', 10)};fontColor=#5D4E00;"
    fill = e.get("fill") or "#FFFFFF"
    stroke = e.get("stroke", GRAY["line"])
    op = f"opacity={int(e['opacity']*100)};" if "opacity" in e else ""
    return base + f"rounded=1;arcSize={min(40, e.get('r', 8)*2)};fillColor={fill};strokeColor={stroke};fontSize={size};fontStyle={1 if e.get('bold') else 0};" + al_s + op


def dio_label(t):
    return esc(t).replace("\n", "&lt;br&gt;")


def to_drawio(pages):
    out = ['<mxfile host="app.diagrams.net" agent="gen_wireframe.py" version="24.7.0">']
    for pid, (slug, title, W, H, els) in enumerate(pages):
        cells = ['<mxCell id="0"/>', '<mxCell id="1" parent="0"/>']
        cells.append(f'<mxCell id="t{pid}" value="{dio_label(title)}" style="text;html=1;fontSize=16;fontStyle=1;align=left;" vertex="1" parent="1"><mxGeometry x="0" y="-40" width="{W}" height="30" as="geometry"/></mxCell>')
        for i, e in enumerate(els):
            cid = e.get("id", f"c{pid}_{i}")
            if e["kind"] == "edge":
                cells.append(f'<mxCell id="{cid}" value="{dio_label(e["label"])}" style="edgeStyle=none;html=1;endArrow=block;strokeColor=#424242;fontSize=10;labelBackgroundColor=#FFFFFF;" edge="1" parent="1" source="{e["src"]}" target="{e["dst"]}"><mxGeometry relative="1" as="geometry"/></mxCell>')
                continue
            h = max(e["h"], 1)
            cells.append(f'<mxCell id="{cid}" value="{dio_label(e["label"])}" style="{dio_style(e)}" vertex="1" parent="1">'
                         f'<mxGeometry x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{h}" as="geometry"/></mxCell>')
        out.append(f'<diagram id="p{pid}" name="{esc(title)}"><mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" page="1" pageWidth="{W+80}" pageHeight="{H+80}" math="0" shadow="0"><root>')
        out.extend(cells)
        out.append("</root></mxGraphModel></diagram>")
    out.append("</mxfile>")
    return "\n".join(out)


S.sort(key=lambda p: p[0])
with open(os.path.join(OUT, "wireframe-ai-smart-expense.drawio"), "w", encoding="utf-8") as f:
    f.write(to_drawio(S))
for slug, title, W, H, els in S:
    sp = os.path.join(OUT, "svg", slug + ".svg")
    with open(sp, "w", encoding="utf-8") as f:
        f.write(to_svg(W, H, els, title))
    subprocess.run(["rsvg-convert", "-z", "2", sp, "-o", os.path.join(OUT, "png", slug + ".png")], check=True)
print("ok", len(S), "pages")
