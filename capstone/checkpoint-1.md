# Checkpoint 1 · Data Governance Charter · Bản tự kiểm cá nhân

> Bản cá nhân được lập từ ZIP Ngày 5. Checkpoint 1 trong handout được thiết kế cho nhóm; repository ZIP không có fork Ngày 2, 3, 4 nên các bằng chứng đó được đánh dấu thiếu, không tự nhận đã xác minh.

| Phần | Bằng chứng (đường dẫn) | Tự đánh giá |
|---|---|---|
| Vai trò và RACI (Ngày 2) | `capstone/van-hanh/charter-v0.md` – RACI đề xuất cá nhân; artifact Ngày 2 chưa được cung cấp | Có bảng RACI với một A/chức danh mỗi quyết định; chưa thể xác nhận trùng bản Ngày 2 |
| Glossary và catalog (Ngày 3) | `capstone/van-hanh/charter-v0.md` – glossary khởi tạo từ dữ liệu Ngày 5; catalog Ngày 3 chưa được cung cấp | Có định nghĩa, owner và cờ dữ liệu cá nhân đề xuất; chưa có baseline catalog thật |
| Quy tắc chất lượng, SLA, lineage cột (Ngày 4) | `capstone/van-hanh/charter-v0.md` – đề xuất chất lượng; artifact Ngày 4 chưa được cung cấp | Có quy tắc và SLA đề xuất; thiếu số liệu thực nghiệm và lineage cột đã xác nhận |
| Phân loại trường (Ngày 5) | `ngay-05/phan-loai-truong.csv` | Đủ 20 trường, có lớp, cờ dữ liệu cá nhân, căn cứ và owner chức danh |
| Ma trận truy cập (Ngày 5) | `ngay-05/ma-tran-truy-cap.csv` | Có 16 tổ hợp vai trò/lớp, mặc định từ chối, có điều kiện ticket và ca |
| Lịch lưu giữ (Ngày 5) | `ngay-05/lich-luu-giu.csv` | Đủ 10 tập, có thời hạn, căn cứ, hành động hết hạn và owner; một số thời hạn nội bộ chờ Pháp chế |

## Soát chéo owner

| CDE | RACI đề xuất | Catalog đề xuất | owners.md Ngày 4 | phan-loai-truong.csv | Khớp? |
|---|---|---|---|---|---|
| gia_cuoc_vnd | Giám đốc Tài chính | Giám đốc Tài chính | Không có trong ZIP | Giám đốc Tài chính | Khớp trong bản cá nhân; thiếu owners.md để xác nhận |
| trang_thai | Giám đốc Vận hành | Giám đốc Vận hành | Không có trong ZIP | Không có trường `trang_thai` trong danh mục Ngày 5 | Chưa đủ bằng chứng |
| tai_xe_id / hồ sơ tài xế | Trưởng phòng Nhân sự | Trưởng phòng Nhân sự | Không có trong ZIP | Trưởng phòng Nhân sự | Khớp trong bản cá nhân; thiếu owners.md để xác nhận |

## Điểm yếu nhất tự thấy

Điểm yếu nhất là thiếu artifact Ngày 2–4 nên chưa thể chứng minh tính nhất quán của RACI, catalog, owners và lineage; số liệu chất lượng cũng chưa thể xác nhận. Cách sửa là lấy đúng các file từ fork Ngày 2–4, đối chiếu owner theo CDE, thay phần đề xuất bằng số liệu/đường dẫn thật và nhờ owner nghiệp vụ duyệt trước khi nộp Checkpoint 1 nhóm.
