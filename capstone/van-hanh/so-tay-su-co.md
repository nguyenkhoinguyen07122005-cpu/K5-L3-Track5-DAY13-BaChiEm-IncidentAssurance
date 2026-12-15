# Sổ tay sự cố dữ liệu và AI của CaseCo · bản nhóm BaChiEm

> Capstone Ngày 13. Bản v0, khóa trước 12:00 ngày 15/12/2026. Thời hạn khoanh vùng ở mục 1 là SLA vận hành nội bộ nhóm đề xuất, không phải thời hạn pháp luật.

## 1. Mức sự cố

| Mức | Khi nào | Ai phải biết ngay | Thời hạn khoanh vùng |
|---|---|---|---|
| 1 · Nghiêm trọng | Trợ lý AI để lộ dữ liệu cá nhân hoặc dữ liệu khách hàng cho người không có quyền xem, hoặc sự cố đang tiếp diễn trên diện rộng | Người phát hiện báo ngay Giám đốc Chăm sóc khách hàng và Trưởng nhóm An ninh thông tin | Vô hiệu hóa trợ lý trong 15 phút (chỉ số "Thời gian từ phát hiện sự cố đến khi vô hiệu hóa trợ lý" trong `kpi.csv`); khoanh vùng xong trong 30 phút |
| 2 · Cao | Có dấu hiệu truy xuất sai quyền hoặc câu trả lời chứa dữ liệu bất thường, nhưng chưa xác nhận lộ dữ liệu | Người phát hiện báo Giám đốc Chăm sóc khách hàng và Trưởng nhóm An ninh thông tin | 1 giờ |
| 3 · Thấp | Lỗi nội dung, lỗi vận hành hoặc lỗi cấu hình chưa gây lộ dữ liệu | Người phát hiện báo trưởng bộ phận phụ trách và ghi vào sổ sự cố | 4 giờ |

## 2. Vai trò

- Chỉ huy sự cố: Giám đốc Chăm sóc khách hàng (chủ hệ thống Trợ lý CaseCo); người thay khi vắng: Trưởng nhóm An ninh thông tin.
- DPO: Cán bộ phụ trách bảo vệ dữ liệu cá nhân (DPO), đánh giá dữ liệu cá nhân bị ảnh hưởng và nghĩa vụ thông báo.
- Kỹ thuật: Trưởng nhóm An ninh thông tin, vô hiệu hóa trợ lý, khoanh vùng và bảo toàn nhật ký.
- Pháp chế: Trưởng phòng Pháp chế, rà mọi nội dung gửi ra ngoài và nghĩa vụ với nhà cung cấp theo hợp đồng.
- Truyền thông: Trưởng phòng Truyền thông, soạn thông báo cho khách và báo chí sau khi Pháp chế và DPO duyệt.

## 3. Ba mươi phút đầu

- Xác nhận dấu hiệu sự cố, ghi thời điểm phát hiện và phạm vi ảnh hưởng vào sổ sự cố.
- Tạm dừng hoặc vô hiệu hóa chức năng trợ lý có nguy cơ gây lộ dữ liệu (khoanh vùng).
- Bảo toàn nhật ký, lịch sử truy xuất và bằng chứng liên quan; không tự ý xóa dữ liệu.
- Báo Chỉ huy, DPO và An ninh thông tin; đánh giá sơ bộ khách hàng và dữ liệu bị ảnh hưởng.

## 4. Thông báo

- Cơ quan chuyên trách: khi sự cố thuộc trường hợp phải thông báo theo quy định pháp luật. Thời hạn: tài liệu tóm tắt của đề (`du-lieu/tom-tat-su-co.md`) ghi 72 giờ kể từ lúc phát hiện; nhóm chưa đối chiếu văn bản gốc nên chưa khẳng định điều, khoản. Người gửi: DPO phối hợp Pháp chế.
- Khách bị ảnh hưởng: thông báo khi có căn cứ và theo phương án Pháp chế và DPO duyệt; nêu loại dữ liệu, ảnh hưởng và hướng xử lý.
- Nhà cung cấp và đối tác: thông báo ngay khi sự cố liên quan tới hệ thống hoặc dữ liệu do nhà cung cấp xử lý; yêu cầu phối hợp điều tra và bảo toàn bằng chứng.

## 5. Bằng chứng

- Giữ gì, ai giữ, bao lâu: giữ nhật ký truy xuất, lịch sử hội thoại, thời điểm phát hiện, tài khoản liên quan, phiên bản cấu hình và mô hình, các thao tác xử lý. Trưởng nhóm An ninh thông tin giữ; DPO giám sát việc bảo toàn bằng chứng có dữ liệu cá nhân. Thời gian lưu theo chính sách lưu trữ hồ sơ và yêu cầu pháp lý; thời hạn cụ thể chưa có, cần ghi vào chính sách nội bộ.

## 6. Sau sự cố

- Họp rút kinh nghiệm (khi nào, ai chủ trì), và điều kiện cho hệ thống chạy lại: họp sau khi sự cố đã được khoanh vùng và xử lý ổn định; Giám đốc Chăm sóc khách hàng chủ trì, có An ninh thông tin, DPO, Pháp chế và bộ phận liên quan. Chạy lại diễn tập khi có thay đổi lớn về mô hình, dữ liệu hoặc quyền truy cập, hoặc sau một sự cố nghiêm trọng.
