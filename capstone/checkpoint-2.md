# Checkpoint 2 · Khung quản trị AI v1 · Nhóm BaChiEm

> Phiếu tự kiểm trước khi nộp Checkpoint 2 (25% điểm khóa học). Mỗi dòng: đường dẫn tới bằng chứng (trong fork này, hoặc ghi rõ fork Ngày nào)
> và một câu nhóm tự đánh giá. Không còn ô “…” trước khi chạy `python3 -m labkit --checkpoint-2`.

| Phần | Bằng chứng (đường dẫn) | Nhóm tự đánh giá (một câu) |
|---|---|---|
| Danh mục AI (Ngày 7) | capstone/khung-ai/danh-muc-ai.csv | Đủ 10 hệ thống AI (4 shadow AI) và 4 quy tắc viết tay, mỗi dòng có owner nghiệp vụ và mức tác động; chưa bổ sung PayLater (U08) và Robotaxi (U09) đã phát hiện ở Lab 8. |
| Xếp loại rủi ro theo hai luật (Ngày 8) | capstone/khung-ai/xep-loai-rui-ro.csv | Có căn cứ điều luật cho từng hệ thống: EU xếp 3 hệ thống rủi ro cao, Việt Nam xếp 0; xếp loại A05, A08 còn dựa trên giả định quan hệ lao động đang chờ Pháp chế xác nhận. |
| Sổ đăng ký AI và chính sách AI (Ngày 9) | capstone/khung-ai/so-dang-ky-ai.csv, capstone/khung-ai/chinh-sach-ai.md | Sổ đăng ký khớp danh mục và có cấp nội bộ, người phê duyệt, hạn thẩm định lại; chính sách có sử dụng bị cấm kiểm được, nhưng cả ba hệ thống CAP_3 đang chạy vẫn ghi kiểm định gần nhất là CHUA. |
| DPIA (Ngày 6) | capstone/khung-ai/danh-gia-tac-dong.md | Nhóm lập từ Ngày 7 nên không có fork Ngày 6 chung và chưa có DPIA riêng; chỉ dùng lại luồng dữ liệu và cơ sở pháp lý của DPIA v1 ở mục 2 file này, DPIA cho v2 vẫn phải do DPO cập nhật. |
| Đánh giá tác động AI (Ngày 9) | capstone/khung-ai/danh-gia-tac-dong.md | Đủ sáu mục với 5 tác hại có người chịu trách nhiệm và đề xuất CHAP_NHAN_CO_DIEU_KIEN; mức khả năng của từng tác hại là ước lượng của nhóm, chưa có số liệu vận hành thật. |
| Kiểm định công bằng (Ngày 10) | ngay-10/kiem-dinh.md | Chốt DI ≥ 0,80 trước khi giảm thiểu, v2 đạt cả ba thuộc tính và báo đủ các chỉ số xấu đi (EO tuổi, PP khu vực); kiểm định chạy trên nhãn tuyển dụng cũ, chưa có giao thoa và khoảng tin cậy. |
| Model card (Ngày 10) | capstone/khung-ai/model-card.md | Đủ mười mục, số liệu chép từ ket-qua/v2 và có bản tóm tắt bằng lời thường cho ứng viên; nhóm từ 50 tuổi chỉ 40 người nên kết quả cho nhóm này chưa đủ cơ sở suy rộng. |

## Soát chéo DriverFast (A10)

Cùng một hệ thống phải mang cùng thông tin ở mọi nơi. Ghi giá trị nhóm dùng ở từng file; cột cuối là `CO` hoặc `KHONG`.

| Thông tin | danh-muc-ai.csv | xep-loai-rui-ro.csv | so-dang-ky-ai.csv | danh-gia-tac-dong.md | model-card.md | Khớp? |
|---|---|---|---|---|---|---|
| Chủ hệ thống | Trưởng phòng Tuyển dụng tài xế (owner) | Trưởng phòng Tuyển dụng tài xế (owner_tuan_thu) | Trưởng phòng Tuyển dụng tài xế (chu_so_huu) | Trưởng phòng Tuyển dụng tài xế (mục 1 và mục 5) | Trưởng phòng Tuyển dụng tài xế (mục 1) | CO |
| Mức rủi ro (bậc EU, mức Việt Nam, cấp nội bộ) | Luật VN THAP; mức tác động CAO (danh mục không có cột bậc EU và cấp nội bộ) | EU CAO, VN THAP | EU CAO, VN THAP, CAP_3 | EU CAO, VN THAP, CAP_3 (mục 1) | EU CAO, VN THAP, CAP_3 (mục 1) | CO |
| Tác hại hay chỉ số công bằng chính | Tác động CAO tới ứng viên tài xế | Phụ lục III điểm 4(a) sàng lọc ứng viên; nghĩa vụ EU-DG quản trị dữ liệu | Quy tắc R3a;R3b;R2a, người phê duyệt UB_AI;DPO | H1 thiên lệch với nữ và nhóm 50+; biện pháp: tỷ số duyệt ≥ 0,8 (Y1) | DI ≥ 0.80 theo giới tính, tuổi, khu vực (mục 4) | CO |

Ghi chú soát chéo: ở dòng Mức rủi ro, model card và đánh giá tác động ban đầu chưa ghi mức rủi ro; nhóm đã thêm vào mục 1 của hai file, chép đúng giá trị từ sổ đăng ký. Danh mục AI và sổ đăng ký mô tả DriverFast v1 đang chạy; đánh giá tác động và model card mô tả v2 đang thẩm định của cùng hệ thống A10.

## Điểm yếu nhất nhóm tự thấy

Điểm yếu nhất là phần dữ liệu nền của khung còn trống. Nhóm lập từ Ngày 7 nên Charter còn để trống các mục Vai trò (RACI), Glossary & catalog, Lineage và chất lượng dữ liệu, Phân loại và truy cập, Bảo vệ dữ liệu cá nhân, và chưa có DPIA riêng; đánh giá tác động chỉ dùng lại một phần DPIA v1 mà chưa kiểm được biện pháp bảo vệ dữ liệu. Thứ hai, cả ba hệ thống CAP_3 (A05, A08, A10) đang chạy mà chưa có kiểm định độc lập; kiểm định Ngày 10 của DriverFast do nhóm tự làm trên nhãn tuyển dụng cũ, chưa có rubric năng lực, chưa kiểm giao thoa giới tính × khu vực, và nhóm từ 50 tuổi chỉ 40 người. Thứ ba, v2 đạt DI nhưng EO theo tuổi và PP theo khu vực xấu đi so với v1, nên mới chỉ đủ cho đề xuất DUYET_CO_DIEU_KIEN, chưa đủ để vận hành.
