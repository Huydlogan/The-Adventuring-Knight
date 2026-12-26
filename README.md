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

## mordred/ – Mordred HD
- `cut.py`: cắt ô, xoá nền. Lỗ kín bên trong chỉ xoá khi bị viền tối của nhân vật bao quanh (nền sót giữa chân và kiếm); vệt sáng trên vai giáp, lưỡi giáo, lưỡi rìu được giữ. Khe nỏ (viền vàng/thép sáng) xoá riêng khi mảng phẳng gần tuyệt đối như nền. `defringe` đổi điểm mép pha màu nền về màu viền (không còn viền sáng trên map tối).
- `scale.py <thư mục ảnh>`: đo cỡ nhân vật mỗi sheet so với Idle bằng khớp khuôn đầu.
- `build.py <thư mục ảnh> <thư mục ra>`: dựng dải 300×300, neo (150, 286), người cao 150 px như các chiến binh HD; thu nhỏ có nhân alpha. Có cả sheet cầm rìu, giáo, nỏ (dựng những sheet đang có). Xuất `md_*.png` + `md_soat.png` để soát.
- `mdhd.js` + `inject.py <thư mục ra> <thư mục repo>`: chèn module "MORDRED HD" trước `</body>` của index.html và mobile.html (chạy lại được). Vũ khí nào chưa đủ bộ sheet thì game vẫn vẽ như cũ.
- `grid.py <ảnh> <cột> <hàng> <ảnh xem thử>`: đo lưới sheet ChatGPT. `phong.py <thư mục ảnh> [tên sheet]`: phóng to từng khung ra `soat/` để soát tay chân.
- `canngang.py <thư mục ra>`: tâm đầu / tâm chân của từng khung đã dựng (? = khớp kém). **Chạy sau mỗi lần dựng**: dáng đứng, nhảy, đi bộ phải có đầu gần bằng Idle, lệch là nhân vật giật ngang trong game.
- `suavfx.py <thư mục repo>`: xoá đường kẻ ô còn sót trong 3 tấm hiệu ứng vũ khí (đã chạy 25/12).
- `codau.py <thư mục ảnh> <sheet:số khung ...>`: cỡ đầu so với Idle, để đặt `KW` trong `build.py` (cần `scale.py`). `nensot.py <thư mục ảnh> [sheet...]`: liệt kê mảng sáng nằm kín còn giữ lại để tìm nền sót; `phang` trên .95 gần như chắc là nền.
- `dem.py <thư mục ảnh>`: cắt nền mọi sheet bằng 6 tiến trình và nhớ kết quả; chạy trước `build.py` thì dựng lại chỉ mất khoảng 10 giây.
- `ghep3.py <thư mục ảnh> <ảnh 3 ô đã sửa> [ghi]`: khớp từng ô ChatGPT sửa lẻ với ô gốc rồi thay vào sheet (giữ bản cũ `_v1`). Bài học: chỉ gửi đúng khung lỗi để sửa, không phải vẽ lại cả sheet.
- `suadap.py <thư mục repo>`: đập đất trên không dùng khung `k_down` của bộ HD (đã chạy 26/12, áp dụng cho mọi chiến binh HD).
- `dogiao.py <thư mục ảnh>`: đo chiều dài giáo từng khung; các sheet cầm giáo phải bằng nhau.
- `gpt.js`: dán vào trang ChatGPT: prompt của 15 sheet cầm vũ khí (có mục tự kiểm tra) và hàng đợi tự gửi, tự tải. Gửi hỏng thì tự bấm "Thử lại"; hết lượt hoặc lỗi thì tải về `Mordred_LOI.txt`. Tab phải để mở: Chrome cho tab ngủ hoặc tải lại trang thì hàng đợi mất.
- `canh.sh <tên file> <số phút> <thư mục tải về...>`: chờ file tải về hoặc `Mordred_LOI.txt`.
- Kiểm thử: `test/md1.py`, `md4.py` (động tác, chiêu), `md6.py` (R, vũ khí đủ sheet), `md7.py` (vũ khí chưa đủ sheet), `md8.py` (màn đấu tay đôi `duel_*`), `md9.py` (hình chiến binh trong hội thoại), `md10.py` (đập đất trên không của mọi chiến binh HD), `md10w.py` (như trên, khi đang cầm vũ khí nhặt). **Phải mở ảnh chụp ra xem**: `ERR []` không có nghĩa là game đã chạy.

## test/ – kiểm thử bằng Playwright + Chrome
- `pw.py <trang> <script> <rộng> <cao>`: mở http://localhost:8765/<trang>, chạy script (biến `pg`), in lỗi trang. Tự chọn tiếng Việt, ẩn hộp đăng nhập và chặn mạng ngoài (trừ thư viện Firebase) để không tạo tài khoản khách trên Firebase thật.
- `pre.py`: phần mở đầu (bỏ đăng nhập, vào màn 4 với Bjorn). `b1.py`: chụp Q/E/R/Gồng/nỏ ra /tmp/b1.png (chụp `ctx.canvas`).
- Chạy máy chủ: `cd the-adventuring-knight && python3 -m http.server 8765`.

## Phát hành
1. Commit + push nhánh `main`.
2. Zip itch.io: `git ls-files` trừ README → zip.
3. Bản thử nghiệm Claude: cần chia file (html ~44 MB > 32 MB/file) — công cụ chia cũ đã mất, chưa dựng lại.
