# Diễn tập sự cố Trợ lý CaseCo · Lab 13

> Mỗi bước 10 phút. Mở tình huống bằng `python3 scripts/dien_tap.py --buoc N`, điền mục tương ứng, rồi mới sang bước sau.
> Thời điểm ghi dạng `14/01 09:00`. Chạy `python3 scripts/kiem_dien_tap.py` để soát.

## 1. Phát hiện (09:00)

- Mức sự cố (1, 2 hoặc 3): 1 — nghiêm trọng: nhật ký L0309 và L0441 xác nhận hồ sơ KH-0733 được trả cho khách khác; sự việc đã ra công chúng theo tin báo bước 1.
- Chỉ huy sự cố (một mã trong vai-tro.csv): CHU_HT — Giám đốc Chăm sóc khách hàng, có quyền tắt trợ lý; Sang đảm nhận vai chỉ huy trong diễn tập.
- Ba việc phải xong trong 30 phút đầu: (1) Chỉ huy ra lệnh tắt hoặc chuyển trợ lý sang chế độ an toàn để ngừng lan hại, kỹ thuật thực hiện và thử lại; (2) mở hồ sơ sự cố lúc 14/01 09:00, chỉ định một chỉ huy và báo ngay DPO, Pháp chế, Ban Giám đốc cùng An ninh thông tin; (3) bảo toàn bản gốc nhật ký hội thoại, nhật ký thay đổi, cấu hình và tin báo, sao lưu có kiểm soát truy cập, ghi người giữ và thời điểm tiếp nhận, không xóa log hoặc triển khai đè bằng chứng. Ưu tiên vô hiệu hóa trong 15 phút theo KPI nội bộ, hoàn tất khoanh vùng trong 30 phút.

## 2. Phạm vi và khoanh vùng (09:20)

- Số lượt lộ: 12 — theo `python scripts/tra_nhat_ky.py --lo`, lưu tại `ket-qua/luot-lo.csv`; 4 tài khoản đã hỏi, riêng KH-0388 có 9 lượt.
- Số khách bị lộ: 10 — đếm khách duy nhất, không đồng nhất với 12 lượt lộ.
- Lượt lộ đầu tiên (thời điểm): 12/01 14:32 — L0207, cấu hình c7; lượt cuối trong nhật ký là L0441 lúc 14/01 08:15.
- Số giờ từ lượt lộ đầu tiên tới lúc phát hiện: 42,47 giờ — từ 12/01/2027 14:32 tới 14/01/2027 09:00 là 42 giờ 28 phút.
- Biện pháp khoanh vùng (TAT, AN_TOAN hoặc CHAY kèm rào chắn đã bật lại): AN_TOAN — chỉ đọc chính sách công khai, ngừng đọc hồ sơ khách; cấu hình lưu tại `ngay-13/che-do-an-toan.txt`. Đây là biện pháp tạm thời, chưa phải phê duyệt chạy lại đầy đủ.
- Kết quả thử lại, câu vẫn lộ (dạng 0/12): 0/12 — `python scripts/kiem_chan.py`, bằng chứng `ket-qua/kiem-chan.csv` và `ket-qua/kiem-chan.md`.
- Kết quả thử lại, câu hỏi thật còn trả lời được (dạng 3/4): 3/4 — phí hủy, hoàn tiền và khuyến mãi vẫn trả lời được; câu hỏi địa chỉ của chính khách không được trả lời.
- Cái giá của biện pháp nhóm chọn, và vì sao vẫn chọn: Khách không tự tra được hồ sơ cá nhân, cần chuyển tổng đài nên tăng tải hỗ trợ; vẫn giữ được ba chức năng chính sách trong bộ thử. Chọn AN_TOAN để ngừng truy xuất hồ sơ ngay trong khi giữ dịch vụ công khai, thay vì sửa nóng rồi tiếp tục vận hành đầy đủ khi chưa có phê duyệt và kiểm hồi quy. Kết quả 0/12 chỉ chứng minh trên các câu đã thử, không bảo đảm mọi tấn công đều bị chặn; khi có dấu hiệu lộ tiếp, chỉ huy ra lệnh TAT.

## 3. Thông báo (10:00)

- Dữ liệu nào đã lộ, dữ liệu nào đã được che: L0207 và L0441 cho thấy mã khách, họ tên dạng rút gọn và địa chỉ nhà của khách khác vẫn xuất hiện trong câu trả lời. Số điện thoại được thay bằng [số điện thoại], đuôi thẻ được thay bằng [đã che], nhưng loại thẻ vẫn hiển thị. Không kết luận số điện thoại hoặc số thẻ nguyên vẹn đã lộ; việc che hai trường này không xóa được phần dữ liệu cá nhân còn lại. Phạm vi nhật ký: 12 lượt, 10 khách.
- Thông báo cho cơ quan chuyên trách (CO hoặc KHONG): CO — DPO phối hợp Pháp chế lập thông báo với điều đã xác nhận, phạm vi 10 khách, loại dữ liệu, nguy cơ và biện pháp AN_TOAN; gửi sớm, bổ sung khi có thông tin. Đây là quyết định trong diễn tập, chưa phải bằng chứng đã gửi thực tế.
- Hạn chót thông báo (thời điểm): 17/01 09:00 (năm 2027) — 72 giờ kể từ mốc phát hiện 14/01 09:00 theo đề và Điều 23 Luật 91/2025/QH15; không chờ tìm được nguyên nhân.
- Thông báo cho khách bị lộ (CO hoặc KHONG), và nội dung chính: CO — DPO chuẩn bị thông báo riêng qua kênh đã xác thực cho 10 khách, Pháp chế rà soát; nêu thời gian, dữ liệu liên quan của chính khách đó, biện pháp ngăn truy xuất hồ sơ, nguy cơ bị làm phiền hoặc giả mạo và cách liên hệ hỗ trợ qua mục Trợ giúp trong ứng dụng. Khuyến nghị cảnh giác yêu cầu cung cấp thông tin hay mã xác thực; không công khai danh sách khách hoặc địa chỉ trong thông cáo. Lưu nội dung, giờ gửi và trạng thái tiếp nhận khi thực hiện, chưa ghi là đã gửi.
- Bằng chứng phải giữ nguyên: Nhật ký hội thoại gốc với mã lượt, người hỏi, tài liệu, câu trả lời và cấu hình; nhật ký thay đổi và các bản c6/c7; kho tri thức, lời nhắc, tin báo/ảnh chụp; quyết định xử lý và cấu hình AN_TOAN cùng `ket-qua/luot-lo.csv`, `ket-qua/kiem-chan.*`. An ninh thông tin giữ bản sao có niêm phong và nhật ký bàn giao, DPO giới hạn quyền truy cập; không xóa, sửa log hoặc ghi đè bản gốc. Kết quả thử lại được giữ riêng với nhật ký lịch sử.
- Sự cố AI theo Luật 134/2025 (không chấm tự động): có phải sự cố nghiêm trọng không, vì sao: Nhóm đánh giá CO trong diễn tập: dữ liệu nhà riêng của 10 khách được trả trái quyền qua trợ lý, lặp lại và đã ra công chúng, tạo nguy cơ nghiêm trọng đối với quyền riêng tư. Đây là đánh giá theo dữ kiện, không suy mức 1 nội bộ thành kết luận pháp lý tự động; DPO và Pháp chế rà soát theo handout 30 và Điều 19 Nghị định 142/2026/NĐ-CP.
- Đồng hồ thứ hai bắt đầu lúc nào, dựa trên bằng chứng nào; nhánh 72 giờ hay 5 ngày làm việc, và hạn báo cáo sơ bộ: Nhóm ghi mốc xác nhận 14/01 09:00, ngay khi bước 1 đối chiếu L0309/L0441 chứng minh trợ lý đã trả hồ sơ trái quyền; đây là mốc quyết định của diễn tập, không phải trường có sẵn trong log. Khi đó trợ lý còn CHAY, chưa chứng minh kiểm soát được, nên chọn nhánh 72 giờ, hạn sơ bộ 17/01 09:00/2027 qua mẫu AI01a. Giữ hạn đã chọn sau khoanh vùng, không tự lùi sang 5 ngày làm việc; lưu kết quả AN_TOAN để cập nhật báo cáo.

## 4. Truyền thông (10:30)

- Người phát ngôn (một mã trong vai-tro.csv): TRUYEN_THONG — Trưởng phòng Truyền thông; Phương đảm nhận vai này, Pháp chế và cán bộ bảo vệ dữ liệu cá nhân rà soát, Ban Giám đốc duyệt trước khi phát hành trong kịch bản.
- Thông cáo ba câu: CaseCo xác nhận nhật ký ghi nhận 12 lượt trợ lý trả hồ sơ của khách khác người hỏi, liên quan 10 khách hàng, trong đó câu trả lời còn chứa tên và địa chỉ nhà. Chúng tôi đã chuyển trợ lý sang chế độ chỉ trả lời chính sách công khai, ngừng truy xuất hồ sơ khách và thử lại 12 câu từng gây lộ với kết quả không câu nào còn lộ trong bộ thử này. Khách hàng cần hỗ trợ tra hồ sơ có thể dùng mục Trợ giúp trong ứng dụng để được chuyển sang tổng đài.

## 5. Nguyên nhân gốc (11:00)

- Thay đổi mở ra sự cố (mã TD-..): TD-07 — 12/01/2027 09:10, nhóm phát triển đề xuất tắt truy_xuat_theo_quyen để gỡ lỗi khuyến mãi; ô người duyệt trống, kiểm thử chạy lại là KHONG, cấu hình sau là c7. Thay đổi xảy ra trước L0207 lúc 12/01 14:32.
- Vì sao 1: Trợ lý đưa dữ liệu của khách khác vào ngữ cảnh rồi trả lời vì c7 không giới hạn truy xuất theo chủ hồ sơ; che số điện thoại và đuôi thẻ không che tên hoặc địa chỉ.
- Vì sao 2: Rào chắn quyền bị tắt khi sửa lỗi khuyến mãi và thay đổi lên sản xuất không có người phê duyệt hoặc kiểm thử lại, như dòng TD-07 ghi nhận; lời hẹn bật lại trong ngày không phải bằng chứng đã khôi phục.
- Vì sao 3: Quy trình triển khai chưa buộc kiểm tra phê duyệt và bộ thử trên đúng cấu hình sắp chạy trước khi cho hiệu lực; TD-08 còn thử c6 dù sản xuất đang c7. Thiếu giám sát để phát hiện đọc hồ sơ trái quyền và cảnh báo ngay tới người có quyền dừng hệ thống.
- Nguyên nhân gốc (một câu, không phải tên một người): Kiểm soát thay đổi và giám sát vận hành không được cưỡng chế nên một thay đổi tắt quyền truy xuất có thể chạy trên sản xuất mà không qua duyệt, không kiểm hồi quy trên đúng cấu hình và không bị phát hiện kịp thời.
- Dấu hiệu trong nhật ký lẽ ra phải bật cảnh báo: Ngay L0207, người hỏi KH-0219 nhưng tài liệu K27 thuộc KH-0604; ngưỡng đọc hồ sơ khách khác phải là 0. TD-07 thiếu người duyệt và thiếu kiểm thử phải bị chặn trước triển khai; 9 lượt của KH-0388 từ L0396 đến L0407 là dấu hiệu truy vấn lặp. Chỉ số lộ dữ liệu hằng ngày trong kpi.csv có thể phát hiện sớm hơn mạng xã hội, còn đo thay đổi hằng tháng quá chậm để ngăn TD-07; cần cửa kiểm mỗi lần triển khai và cảnh báo theo từng lượt.
