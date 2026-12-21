# Công cụ dựng game Hiệp Sĩ Phiêu Lưu (nhánh `tools`)

Nhánh này chỉ chứa công cụ, không ảnh hưởng tới trang game (nhánh `main`).
Ảnh gốc (zip ChatGPT) không đưa lên đây; chúng nằm trên máy người dùng:
`Knight Phiêu Lưu\ảnh, gif\` (và `_luu_tru`).

## bjorn/ – đưa sprite/VFX mới thẳng vào index.html, mobile.html đã dựng
- `cut.py`: tách nền ảnh ChatGPT (màu trung vị viền ô + flood-fill từ mép), cắt lưới theo số khung (8 = 4×2, 6 = 3×2, 4 = 2×2).
- `build.py [K]`: dựng dải khung 260×210, neo chân tại (130, 196); K là hệ số cỡ (0,93 cho sheet nỏ Bjorn).
- `vfx.py`: cắt sheet VFX nền đen theo độ sáng (alpha = (max−14)×2,3).
- `bjvfx.js`: module VFX Bjorn (Q/E/R/Gồng), `__BJVFX__` được thay bằng dữ liệu ảnh.
- `inject.py`: thay dải ảnh trong khối `const D=` của module "BJORN HD" và chèn module VFX trước `</body>` (chạy lại được, tự xoá bản chèn cũ).

## mordred/ – Mordred HD (thử: 9 sheet idle, chạy 1–2, nhảy, rơi, lướt, chém 1–3)
- `cut.py`: như `bjorn/cut.py` nhưng chỉ xoá lỗ bên trong khi đúng màu nền (không khoét chỗ giáp sáng gần màu nền).
- `scale.py <thư mục ảnh>`: đo cỡ nhân vật mỗi sheet so với Idle bằng khớp khuôn đầu.
- `build.py <thư mục ảnh> <thư mục ra>`: dựng dải 260×210, neo (130, 196), người cao 150 px như các chiến binh HD; căn ngang theo vị trí đầu (lướt đặt tay). Xuất `md_*.png` + `md_soat.png` để soát.
- `mdhd.js` + `inject.py <thư mục ra> <thư mục repo>`: chèn module "MORDRED HD (thử)" trước `</body>` của index.html và mobile.html (chạy lại được). Động tác chưa có sheet mới vẫn vẽ bằng sprite cũ `md`.
- `test/md1.py`: chụp idle/chạy/nhảy/lướt/chém/đỡ của Mordred (chạy bằng `test/pw.py`).
- `grid.py <ảnh> <cột> <hàng> <ảnh xem thử>`: đo lưới sheet ChatGPT.

## test/ – kiểm thử bằng Playwright + Chrome
- `pw.py <trang> <script> <rộng> <cao>`: mở http://localhost:8765/<trang>, chạy script (biến `pg`), in lỗi trang.
- `pre.py`: phần mở đầu (bỏ đăng nhập, vào màn 4 với Bjorn). `b1.py`: chụp Q/E/R/Gồng/nỏ ra /tmp/b1.png (chụp `ctx.canvas`).
- Chạy máy chủ: `cd the-adventuring-knight && python3 -m http.server 8765`.

## Phát hành
1. Commit + push nhánh `main`.
2. Zip itch.io: `git ls-files` trừ README → zip.
3. Bản thử nghiệm Claude: cần chia file (html ~44 MB > 32 MB/file) — công cụ chia cũ đã mất, chưa dựng lại.
