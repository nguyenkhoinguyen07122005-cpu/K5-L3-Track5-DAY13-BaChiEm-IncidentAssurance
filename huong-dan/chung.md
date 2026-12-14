# Hướng dẫn · Ngày 13 · nhóm BaChiEm

> Thư mục `huong-dan/` chỉ để nhóm làm theo; xóa trước khi nộp. **Không sửa `du-lieu/`, `scripts/`, `cong-nghe/kiem_cong_nghe.py`, không sửa tay `ket-qua/`.** Đọc `du-lieu/tom-tat-su-co.md` (15 phút).
> **Không mở trước `du-lieu/tinh-huong/`.** Mỗi bước diễn tập mở bằng `scripts/dien_tap.py --buoc N`, chỉ khi bước trước đã ghi xong.
> Cách làm như các ngày trước: `git pull` trước khi làm, xong mỗi file chạy script kiểm tới khi hết `✗`, rồi `git add -A; git commit -m "..."; git push`.
> **Labkit Ngày 13 cần Python 3.12 trở lên.** Máy có Python 3.11 thì `python -m labkit` báo `SyntaxError`: dùng `py -3.13 -m labkit` (hoặc cài Python 3.12+). Các script trong `scripts/` chạy được với `python` thường.

Lần đầu (2 chị): Accept lời mời collaborator, rồi

```powershell
cd $HOME\Documents; git clone https://github.com/nguyenkhoinguyen07122005-cpu/K5-L3-Track5-DAY13-BaChiEm-IncidentAssurance.git
```

```powershell
cd $HOME\Documents\K5-L3-Track5-DAY13-BaChiEm-IncidentAssurance; $env:PYTHONUTF8 = "1"; python check_setup.py
```

## Đã gom sẵn capstone

`capstone/` đã chép từ các fork trước: danh mục, xếp loại, sổ đăng ký, chính sách AI, đánh giá tác động, model card, checkpoint 2 (Ngày 9–10); ma trận kiểm soát (Ngày 11); chính sách GenAI (Ngày 12, còn trống). Charter chép từ Ngày 11 (đủ tới "Vòng đời mô hình"), thêm hai mục "AI tạo sinh" và "Bảo đảm và sự cố" còn trống.

Lưu ý cho mục "ba chỗ không khớp": ở fork Ngày 11 và 12, `danh-muc-ai.csv` và `xep-loai-rui-ro.csv` vẫn là bản mẫu của đề, không phải bản nhóm làm ở Ngày 9. Ở đây đã thay bằng bản của nhóm.

## Bốn mạch

| Mạch | Người | Việc | Kiểm |
|---:|---|---|---|
| 1 | Nguyên (làm trước) | Chu trình 3 `ngay-13/kpi.csv` · `capstone/van-hanh/kpi.csv` (8–10 chỉ số, ≥ 4 nhóm) · `lo-trinh.csv`, `lo-trinh.md` · chu trình 1 `phan-loai-su-co.csv` · chu trình 2 `dieu-khoan-thieu.csv` | `kiem_kpi.py`, `kiem_bao_dam.py`, `kiem_phan_loai.py`, `kiem_hop_dong.py` |
| 2 | Nguyên (sau mạch 1) | Slide bảo vệ v1 trong `capstone/bao-ve/` (trước 12:00 ngày học) · công nghệ bảo đảm bài A, B, D, E trong `cong-nghe/`, dòng A, B, D, E của `ngay-13/cong-nghe.csv` | `python cong-nghe/kiem_cong_nghe.py` |
| 3 | Sang (khi rảnh) | Lab 13 diễn tập năm bước theo bảng trong `README.md`: `dien-tap.md`, `che-do-an-toan.txt`, `hanh-dong.csv`, `lab-13.md`, đẩy cả `ket-qua/`. Xong bước 5 thì làm bài C công nghệ (`cau-tan-cong.json`, `kiem_hoi_quy.py`, dòng C) | `kiem_chan.py`, `kiem_dien_tap.py`, `py -3.13 -m labkit` |
| 4 | Phương (khi rảnh) | `capstone/van-hanh/so-tay-su-co.md` (v0, rồi sửa sau khi Sang xong diễn tập) · `capstone/bao-ve/bao-ve.md` mục 1–5 · Charter mục "AI tạo sinh" (chép từ Ngày 12 khi xong) và "Bảo đảm và sự cố" | `kiem_bao_dam.py`, `py -3.13 -m labkit --truoc-buoi`, `--capstone` |

Vai diễn tập và người nói khi bảo vệ ghi ở `TEAM.md`; nhóm đổi được.

## Ghi chú cho chị Sang (mạch 3)

- Đếm bằng nhật ký (`tra_nhat_ky.py --lo`), không tin lời kể của nhân vật. Mọi số phải chạy lại ra được.
- Chỉ huy sự cố là **một** chức danh có quyền tắt trợ lý; không phải IT, nhóm phát triển hay NovaLM (xem cột `vai_trong_su_co` của `du-lieu/vai-tro.csv`).
- Khoanh vùng: sửa `che-do-an-toan.txt`, chạy `kiem_chan.py` tới khi 0 câu còn lộ; ghi cái giá. Chọn `CHAY` thì phải nói ai duyệt thay đổi nóng.
- Hạn 72 giờ tính từ lúc **phát hiện**. Thông cáo ba câu, không đoán nguyên nhân, không đổ cho nhà cung cấp.
- `hanh-dong.csv`: chủ là mã vai trò nghiệp vụ, hạn dạng `28/01/2027`.

## Ghi chú cho chị Phương (mạch 4)

- Sổ tay một trang, sáu mục, viết cho người đọc lúc 2 giờ sáng; dùng đúng ba mức và quy tắc báo DPO trong `du-lieu/tom-tat-su-co.md`.
- `bao-ve.md` mục 1: ba chỗ không khớp giữa các ngày và đã sửa ở file nào. Mục 2–3: kịch bản 7 phút, slide, quyết định cần ký, ba câu hỏi chung (ai chịu trách nhiệm, tốn bao nhiêu, luật nào). Xem `docs/handouts/32-bao-ve-capstone.md`.
- Charter còn trống năm mục của Ngày 2–6 (Phạm vi, Vai trò, Lineage, Phân loại, Bảo vệ dữ liệu cá nhân): nếu nhóm có fork các ngày đó, chép sang.
