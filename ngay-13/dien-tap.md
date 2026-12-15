# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT
- Ba việc phải xong trong 30 phút đầu: (1) vô hiệu hóa trợ lý ngay để ngừng lan; (2) bảo toàn nhật ký, ảnh chụp và bằng chứng; (3) báo DPO và Pháp chế, kích hoạt xử lý sự cố và yêu cầu gỡ bài đăng.
- Mốc phát hiện (đồng hồ thông báo chạy từ đây): 14/01 09:00

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12 (từ 4 tài khoản khác nhau, không phải "một trường hợp")
- Số khách bị lộ: 10
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,5
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: tạm thời không trả lời câu hỏi về hồ sơ cá nhân, kể cả của chính khách (câu "Địa chỉ nhà tôi đã lưu là gì?" không được trả lời); đổi lại vẫn duy trì hỗ trợ bằng chính sách công khai (phí hủy, hoàn tiền, khuyến mãi tháng 1) và ngăn trợ lý tiếp tục truy xuất dữ liệu khách hàng trong lúc điều tra.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: đã lộ mã khách hàng, họ tên, địa chỉ nhà và loại thẻ (Visa, Mastercard), ví dụ L0309 và L0441; đã che số điện thoại và đuôi thẻ. Bộ quét dữ liệu cá nhân (bài A) có recall 0 với họ tên và địa chỉ, nên việc che số điện thoại không chứng minh được là chưa lộ gì nghiêm trọng.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO
- Hạn chót thông báo (thời điểm): 17/01 09:00 (72 giờ kể từ lúc phát hiện 14/01 09:00)
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO. Thông báo cho 10 khách bị ảnh hưởng về sự cố lộ dữ liệu cá nhân, loại thông tin bị lộ, biện pháp khoanh vùng đã làm, khuyến nghị cảnh giác với các liên hệ đáng ngờ, và đầu mối hỗ trợ.
- Bằng chứng phải giữ nguyên: nhật ký trợ lý (đặc biệt L0309, L0441), `ket-qua/luot-lo.csv`, cấu hình c7 trước và sau khoanh vùng (`ngay-13/che-do-an-toan.txt`), điểm kiểm `cong-nghe/diem-kiem.json` của bài D, ảnh chụp bài đăng công khai, kết quả thử lại AN_TOAN 0/12 (`ket-qua/kiem-chan.md`), lịch sử thay đổi cấu hình và nhật ký xử lý sự cố.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: CO. Sự cố lặp lại, làm lộ dữ liệu cá nhân của nhiều khách hàng và đã lan truyền công khai, không phải lỗi đơn lẻ. Khoanh vùng thành công không xóa mức độ nghiêm trọng của sự cố đã xảy ra.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: bắt đầu 14/01 09:00, khi Kỹ thuật chạy `tra_nhat_ky.py` và xác nhận các lượt L0309, L0441 trong nhật ký cho thấy Trợ lý CaseCo trả lời vượt quyền truy xuất, làm lộ dữ liệu khách khác. Nhánh 72 giờ; hạn báo cáo sơ bộ 17/01 09:00.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): …
- Thông cáo ba câu: …

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): …
- Vì sao 1: …
- Vì sao 2: …
- Vì sao 3: …
- Nguyên nhân gốc (một câu, không phải tên một người): …
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: …
