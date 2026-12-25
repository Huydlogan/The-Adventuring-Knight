#!/bin/bash
# canh.sh <tên file tải về> <số phút> <thư mục tải về...>: thoát khi file tải về xuất hiện, khi trang ChatGPT báo lỗi (Mordred_LOI.txt do gpt.js tạo) hoặc hết giờ
n=$1; p=$2; shift 2
tim(){ for d in "${D[@]}"; do ls "$d/"$1 2>/dev/null; done | head -1; }
D=("$@")
for i in $(seq 1 $((p*12))); do
  f=$(tim "$n*.png"); [ -n "$f" ] && { echo "$f"; sleep 2; exit 0; }
  l=$(tim "Mordred_LOI*.txt"); [ -n "$l" ] && { echo "CHATGPT BAO LOI:"; cat "$l"; rm "$l"; exit 0; }
  sleep 5; done
echo "HET GIO, chua thay $n"
