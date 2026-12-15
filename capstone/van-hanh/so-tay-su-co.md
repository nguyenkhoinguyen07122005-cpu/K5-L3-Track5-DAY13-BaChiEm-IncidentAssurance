# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm BaChiEm

> Capstone Ngày 13. Bản sửa sau diễn tập Lab 13 ngày 15/12/2026 (bản v0 khóa trước 12:00 cùng ngày). Ba mức và quy tắc báo DPO theo `du-lieu/tom-tat-su-co.md` mục 2; mốc 15 phút là chỉ số nội bộ trong `kpi.csv`, không phải thời hạn pháp luật. Mã vai trò theo `du-lieu/vai-tro.csv`.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 · Nghiêm trọng | Lộ, dùng sai hay đưa ra ngoài dữ liệu cá nhân của khách; thiệt hại tiền hoặc an toàn; đã ra công chúng. Ví dụ: trợ lý trả hồ sơ của khách khác (Lab 13: 12 lượt, 10 khách) | Chỉ huy sự cố (`CHU_HT`), DPO, Pháp chế, Ban Giám đốc, An ninh thông tin | Tắt hoặc chuyển trợ lý sang `AN_TOAN` trong 15 phút; khoanh vùng xong và thử lại đạt 0 câu lộ trong 30 phút |
| 2 · Đáng kể | Hệ thống AI vượt ngưỡng dừng; sai lặp lại với nhiều khách; suýt mất tiền; thay đổi lên sản xuất không có người duyệt | Chủ hệ thống, Trưởng phòng Rủi ro AI | Trong ngày |
| 3 · Nhỏ | Một lỗi đơn lẻ, không có dữ liệu cá nhân, đã có cách xử lý | Chủ hệ thống | Trong tuần |

Không ngoại lệ: **có dữ liệu cá nhân liên quan thì báo DPO và Pháp chế ngay**, kể cả khi lỗi có vẻ nhỏ. Còn nghi ngờ giữa hai mức thì xếp mức cao hơn, hạ mức sau.

## 2. Vai trò

- Chỉ huy sự cố: Giám đốc Chăm sóc khách hàng (`CHU_HT`, chủ hệ thống Trợ lý CaseCo, có quyền tắt trợ lý); người thay khi vắng hoặc ngoài giờ: Trưởng nhóm An ninh thông tin trực ca (`AN_NINH`). Chỉ một người ra lệnh.
- DPO (`DPO`): xác định dữ liệu nào đã lộ bằng cách đọc nguyên câu trả lời (che số điện thoại không có nghĩa là không lộ), giữ hai đồng hồ, soạn thông báo cho cơ quan và cho khách.
- Kỹ thuật (`AN_NINH`, nhóm phát triển làm theo lệnh): đổi `che-do-an-toan.txt`, chạy `kiem_chan.py` để chứng minh khoanh vùng có tác dụng, niêm phong nhật ký. Nhóm phát triển và NovaLM sửa theo lệnh của chỉ huy, không chỉ huy và không tự đóng sự cố.
- Pháp chế (`PHAP_CHE`): rà mọi câu gửi ra ngoài; đòi NovaLM thực hiện nghĩa vụ theo hợp đồng (báo sự cố trong 24 giờ, giữ bằng chứng).
- Truyền thông (`TRUYEN_THONG`): người phát ngôn duy nhất; thông cáo ba câu, chỉ nêu điều đã xác nhận, không đoán nguyên nhân, không đổ cho nhà cung cấp; Ban Giám đốc duyệt.

## 3. Ba mươi phút đầu

- Phút 0–15 · Khoanh vùng trước, tìm nguyên nhân sau: chỉ huy ra lệnh chuyển `AN_TOAN` (hoặc `TAT` nếu vẫn lộ), kỹ thuật chạy `kiem_chan.py` tới khi 0 câu còn lộ. Không “sửa nóng rồi chạy tiếp” khi chưa ai duyệt.
- Mở sổ sự cố: ghi thời điểm phát hiện (đồng hồ 72 giờ chạy từ đây), mức, tên một chỉ huy.
- Báo ngay DPO, Pháp chế, Ban Giám đốc (mức 1).
- Giữ nguyên nhật ký hội thoại, nhật ký thay đổi, cấu hình đang chạy: sao lưu và ghi điểm kiểm niêm phong (`cong-nghe/niem_phong.py --niem`) trước mọi thao tác. Không xóa, không “dọn log”, không triển khai đè.
- Đếm phạm vi bằng nhật ký (`tra_nhat_ky.py --lo`), không tin lời kể: “chỉ một trường hợp” ở Lab 13 thực tế là 12 lượt, 10 khách, kéo dài 42 giờ 28 phút trước khi phát hiện.

## 4. Thông báo

- Cơ quan chuyên trách bảo vệ dữ liệu cá nhân: khi vi phạm có thể gây tổn hại; chậm nhất 72 giờ kể từ khi phát hiện (Luật 91/2025/QH15 Điều 23; nội dung theo Nghị định 356/2025/NĐ-CP). DPO soạn, Pháp chế rà, gửi với điều đã biết rồi bổ sung sau, không chờ tìm ra nguyên nhân.
- Đồng hồ thứ hai, sự cố AI nghiêm trọng (Luật 134/2025/QH15 Điều 12, Nghị định 142/2026/NĐ-CP Điều 19): chạy từ lúc xác nhận là sự cố AI. Báo cáo sơ bộ mẫu AI01a qua cổng một cửa trong 72 giờ nếu khẩn cấp hoặc chưa kiểm soát được, còn lại 5 ngày làm việc; báo cáo chính thức 15 ngày sau. Đã chọn nhánh 72 giờ thì giữ, không tự lùi sau khi khoanh vùng. RR_AI soạn, Pháp chế rà.
- Khách bị ảnh hưởng: DPO thông báo riêng qua kênh đã xác thực, chỉ nêu dữ liệu của chính khách đó, nguy cơ (bị làm phiền, giả mạo), việc CaseCo đã làm và cách liên hệ; không công khai danh sách hay địa chỉ.
- Nhà cung cấp và đối tác: Pháp chế báo NovaLM ngay khi sự cố chạm tới mô hình hay dữ liệu họ xử lý, yêu cầu giữ bằng chứng. Hợp đồng chia chi phí, không chuyển trách nhiệm với khách sang NovaLM.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: nhật ký hội thoại gốc (mã lượt, người hỏi, tài liệu, câu trả lời, cấu hình), nhật ký thay đổi và các bản cấu hình, tin báo và ảnh chụp, danh sách lượt lộ, kết quả thử lại (`ket-qua/`), mọi quyết định có giờ và người ra lệnh, thông báo đã gửi và giờ gửi. Trưởng nhóm An ninh thông tin giữ bản sao niêm phong kèm nhật ký bàn giao; điểm kiểm do một bên độc lập với đội vận hành trợ lý giữ; DPO giới hạn quyền xem phần có dữ liệu cá nhân. Đề xuất nội bộ: giữ ít nhất 24 tháng sau khi đóng sự cố hoặc tới khi hết tranh chấp; Pháp chế xác nhận thời hạn trước khi ban hành. Kết quả thử lại giữ riêng, không ghi đè nhật ký lịch sử.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: Ủy ban Quản trị AI họp trong 5 ngày làm việc sau khi khoanh vùng xong (Lab 13 họp bất thường 14:00 cùng ngày); Trưởng phòng Rủi ro AI chuẩn bị hồ sơ: hỏi “vì sao” tới khi ra một kiểm soát còn thiếu, không tới tên một người. Mỗi hành động có một chủ là mã vai trò, có hạn và bằng chứng đóng (`ngay-13/hanh-dong.csv`). Chỉ cho trợ lý chạy lại khi đủ ba điều: (1) bản cấu hình sẽ chạy đã bật lại `truy_xuat_theo_quyen`; (2) bộ kiểm thử chạy trên đúng định danh cấu hình đó cho 0 lượt đọc hồ sơ khách khác, câu hỏi thật đạt và 0 hồi quy (`cong-nghe/kiem_hoi_quy.py`), kể cả câu C08 còn lọt; (3) Ủy ban Quản trị AI ký duyệt. Diễn tập lại 2 lần mỗi năm (`lo-trinh.csv` Q4) và sau mỗi thay đổi mô hình nền, kho tài liệu hay quyền truy xuất.
