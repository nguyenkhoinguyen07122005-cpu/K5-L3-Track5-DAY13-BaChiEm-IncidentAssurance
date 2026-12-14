# Khung quản trị AI của CaseCo

Phần thứ hai của capstone, nộp ở **Checkpoint 2 (hôm nay, Ngày 10)** cùng phiếu `capstone/checkpoint-2.md`.

| Ngày | File trong thư mục này |
|---|---|
| 7 | `danh-muc-ai.csv`: danh mục hệ thống AI |
| 8 | `xep-loai-rui-ro.csv`: mức rủi ro theo EU AI Act và Luật 134/2025, nghĩa vụ chính |
| 9 | `so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md` |
| 10 | `model-card.md`: model card của DriverFast sau kiểm định công bằng |

## Trước khi làm Ngày 10
`danh-muc-ai.csv` và `xep-loai-rui-ro.csv` là **bản tham khảo của lớp**. `so-dang-ky-ai.csv`, `chinh-sach-ai.md`, `danh-gia-tac-dong.md`
trong repo này là **mẫu trống**: chép đè bằng bản của nhóm từ fork Ngày 9. DPIA của nhóm ở fork Ngày 6 (`capstone/dpia-nhap.md`):
chép vào fork này hoặc ghi rõ đường dẫn fork Ngày 6 trong phiếu Checkpoint 2.

## Kiểm
```bash
python3 scripts/kiem_model_card.py
python3 -m labkit --checkpoint-2
```
