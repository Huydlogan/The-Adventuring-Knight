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

## test/ – kiểm thử bằng Playwright + Chrome
- `pw.py <trang> <script> <rộng> <cao>`: mở http://localhost:8765/<trang>, chạy script (biến `pg`), in lỗi trang.
- `pre.py`: phần mở đầu (bỏ đăng nhập, vào màn 4 với Bjorn). `b1.py`: chụp Q/E/R/Gồng/nỏ ra /tmp/b1.png (chụp `ctx.canvas`).
- Chạy máy chủ: `cd the-adventuring-knight && python3 -m http.server 8765`.

## Phát hành
1. Commit + push nhánh `main`.
2. Zip itch.io: `git ls-files` trừ README → zip.
3. Bản thử nghiệm Claude: cần chia file (html ~44 MB > 32 MB/file) — công cụ chia cũ đã mất, chưa dựng lại.
