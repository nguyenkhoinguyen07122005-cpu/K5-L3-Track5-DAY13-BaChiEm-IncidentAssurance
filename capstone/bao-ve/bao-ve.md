# Bảo vệ capstone · nhóm BaChiEm

> Mục 1–3 nộp **trước 12:00 ngày học** (`python3 -m labkit --truoc-buoi`). Mục 4–5 nộp **trước 23:59** (`python3 -m labkit --capstone`).
> Thay mọi “…”. Hướng dẫn: `docs/handouts/32-bao-ve-capstone.md`.

## 1. Ba chỗ không khớp giữa các ngày, và cách đã sửa

| # | Chỗ không khớp (file và ngày) | Đã sửa thế nào, ở file nào |
|---:|---|---|
| 1 | Thời hạn khoanh vùng sự cố mức 1 lệch nhau: Ngày 4 (`capstone/chat-luong/sla.csv`, Charter mục Lineage) ghi 4 giờ cho sự cố chất lượng dữ liệu; Ngày 13 (`capstone/van-hanh/kpi.csv`, `lo-trinh.csv` Q4) ghi vô hiệu hóa trợ lý trong 15 phút | Thống nhất một bảng phân cấp cho sự cố AI trong `capstone/van-hanh/so-tay-su-co.md` mục 1: mức 1 vô hiệu hóa trong 15 phút, khoanh vùng xong trong 30 phút; mức 2 trong ngày; mức 3 trong tuần (theo `du-lieu/tom-tat-su-co.md` mục 2; bản v0 ghi 1 giờ và 4 giờ, đã sửa sau diễn tập). Mức 1 khớp chỉ số trong `kpi.csv` và việc Q4 trong `lo-trinh.csv`; SLA 4 giờ của Ngày 4 chỉ áp dụng cho quy tắc chất lượng dữ liệu |
| 2 | Chủ chỉ số đơn vị tiền tệ: `capstone/van-hanh/kpi.csv` (Ngày 13) ghi `CHU_DL`, còn quy tắc DQ-R13 trong `capstone/chat-luong/sla.csv` và `quy-tac-cde.md` (Ngày 4) có owner là Kế toán trưởng | Thống nhất Kế toán trưởng là người chịu trách nhiệm nghiệp vụ về chỉ số tiền tệ; ghi vào cột `nguon_du_lieu` của chỉ số trong `kpi.csv`. Mã `CHU_DL` vẫn đứng tên chỉ số vì `du-lieu/vai-tro.csv` của Ngày 13 không có Kế toán trưởng |
| 3 | RACI Ngày 5 (Charter mục Vai trò) và RACI Ngày 2 (`capstone/quyet-dinh/0002-*.md`, `0003-*.md`, A là Chủ tịch hội đồng dữ liệu) chưa đối chiếu, có thể có hai người chịu trách nhiệm cuối cho cùng một quyết định | Đối chiếu trong `capstone/van-hanh/charter-v0.md` mục Vai trò: thêm dòng "Dùng dữ liệu khách hàng cho mục đích mới hoặc chia sẻ ra ngoài" với A là Chủ tịch hội đồng dữ liệu theo Ngày 2, và ghi rõ các dòng Ngày 5 chỉ áp dụng cho định nghĩa, phân loại, cấp quyền và xóa dữ liệu |

## 2. Kịch bản 7 phút

| Phần | Phút | Ai nói | Một câu chính |
|---|---|---|---|
| Sự cố hôm nay đã dạy gì | 1 | @ngocsangnguyen | Nhật ký ghi 12 lượt lộ hồ sơ của 10 khách, bắt đầu 42 giờ 28 phút trước khi phát hiện, vì TD-07 tắt truy xuất theo quyền mà không ai duyệt; chuyển `AN_TOAN` cho 0/12 câu lộ, giữ 3/4 câu hỏi thật, và framework lẽ ra chặn ở cửa duyệt thay đổi. |
| Hiện trạng và rủi ro của CaseCo | 1 | @daothithuphuong-1801 | CaseCo có bốn hệ thống AI ở các mức rủi ro khác nhau; mức trưởng thành hiện tại là 2/5, mục tiêu 3/5 sau 12 tháng. |
| Framework: vai trò, chính sách, kiểm soát | 2 | @daothithuphuong-1801 | Trách nhiệm và kiểm soát được đặt xuyên suốt năm khối: Dữ liệu, AI và mô hình, Sự cố, Bên thứ ba, Con người. |
| Năm ưu tiên | 1 | @nguyenkhoinguyen07122005-cpu | Ưu tiên kiểm soát quyền truy xuất, quy trình xử lý sự cố, phê duyệt thay đổi cấu hình, đào tạo nhân viên và diễn tập ứng phó. |
| Chi phí và chỉ số | 1 | @nguyenkhoinguyen07122005-cpu | Năm đầu cần khoảng 0,8 FTE trong 12 tháng và 180 triệu VND; theo dõi bằng chỉ số lộ dữ liệu, thời gian vô hiệu hóa, thay đổi cấu hình và đào tạo. |
| Quyết định cần lãnh đạo ký | 1 | @ngocsangnguyen | Đề nghị Hội đồng quản trị phê duyệt lộ trình quản trị dữ liệu và AI 12 tháng, năm ưu tiên và ngân sách dự kiến. |

## 3. Slide và quyết định cần ký

- Slide (file trong `capstone/bao-ve/` hoặc link xem được không cần đăng nhập): `capstone/bao-ve/slide-v1.pptx`
- Quyết định nhóm xin lãnh đạo CaseCo ký hôm nay (một câu, có người ký, có hạn): Chủ tịch Hội đồng quản trị phê duyệt lộ trình quản trị dữ liệu và AI 12 tháng, gồm năm ưu tiên và ngân sách 180 triệu VND, hạn 15/12/2026.
- Câu trả lời đã chuẩn bị cho ba câu hỏi chung:
  - Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa: Giám đốc Chăm sóc khách hàng chịu trách nhiệm điều phối và xử lý sự cố (chỉ huy, `so-tay-su-co.md` mục 2); Trưởng nhóm An ninh thông tin khoanh vùng và vô hiệu hóa trợ lý; DPO và Trưởng phòng Pháp chế đánh giá nghĩa vụ bảo vệ dữ liệu và thông báo. Chỉ số báo động: tỷ lệ lượt trả lời lộ dữ liệu của khách khác, theo dõi hằng ngày (`kpi.csv`).
  - Năm đầu tốn bao nhiêu, lấy từ ngân sách nào: khoảng 0,8 FTE bình quân trong 12 tháng và 180 triệu VND (0,8 FTE × 12 tháng × 15 triệu VND đơn giá giả định = 144 triệu, cộng 25% dự phòng cho kiểm thử, diễn tập và đánh giá độc lập = 36 triệu). Nguồn đề xuất: ngân sách vận hành CNTT, chuyển đổi số và ngân sách tuân thủ, an ninh thông tin; đây là ước tính của nhóm, chưa xác nhận được cấp.
  - Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào: Luật Bảo vệ dữ liệu cá nhân. Nhóm mới đọc tài liệu tóm tắt của đề (`du-lieu/tom-tat-su-co.md`), chưa đối chiếu văn bản gốc nên chưa khẳng định điều, khoản và thời hạn cụ thể.

## 4. Câu hỏi của hội đồng và câu trả lời

> Ghi trong lúc hỏi đáp, sửa lại sau buổi. Ít nhất ba câu. Ghi cả câu nhóm chưa trả lời được.

Ngày 15/12/2026 lab coach không tổ chức phần bảo vệ, nên nhóm không nhận câu hỏi nào từ hội đồng. Ba dòng dưới ghi ba câu hỏi chung nhóm đã chuẩn bị ở mục 3, không phải câu hội đồng đã hỏi.

| # | Câu hỏi | Nhóm đã trả lời | Sau buổi, nhóm trả lời lại thế nào |
|---:|---|---|---|
| 1 | Ai chịu trách nhiệm khi trợ lý làm lộ dữ liệu lần nữa (câu hỏi chung, chưa được hỏi) | Không có phiên hỏi đáp: ngày 15/12/2026 lab coach không tổ chức bảo vệ trước hội đồng, lớp chỉ làm và nộp bài. | Giữ câu trả lời ở mục 3: Giám đốc Chăm sóc khách hàng chỉ huy sự cố (`so-tay-su-co.md` mục 2); Trưởng nhóm An ninh thông tin khoanh vùng; DPO và Pháp chế đánh giá nghĩa vụ thông báo. |
| 2 | Năm đầu tốn bao nhiêu, lấy từ ngân sách nào (câu hỏi chung, chưa được hỏi) | Không có phiên hỏi đáp: ngày 15/12/2026 lab coach không tổ chức bảo vệ trước hội đồng, lớp chỉ làm và nộp bài. | Giữ câu trả lời ở mục 3: khoảng 0,8 FTE và 180 triệu VND (144 triệu cộng 25% dự phòng), đơn giá 15 triệu VND/FTE/tháng là giả định. |
| 3 | Luật nào bắt buộc CaseCo làm việc ưu tiên số 1, và nhóm đã kiểm ở nguồn nào (câu hỏi chung, chưa được hỏi) | Không có phiên hỏi đáp: ngày 15/12/2026 lab coach không tổ chức bảo vệ trước hội đồng, lớp chỉ làm và nộp bài. | Chưa trả lời đầy đủ: nhóm mới đọc tóm tắt của đề (`du-lieu/tom-tat-su-co.md`), chưa đối chiếu văn bản gốc Luật Bảo vệ dữ liệu cá nhân nên chưa khẳng định điều, khoản và thời hạn. |

## 5. Việc đã sửa sau bảo vệ

| Góp ý (từ hội đồng, nhóm phản biện hoặc diễn tập) | Đã sửa ở file nào | Chưa sửa thì vì sao |
|---|---|---|
| Diễn tập: sổ tay v0 đặt mức 2 là 1 giờ, mức 3 là 4 giờ, lệch ba mức của đề; chưa có đồng hồ thứ hai (Luật 134/2025) và điều kiện cho chạy lại | `capstone/van-hanh/so-tay-su-co.md` mục 1, 4, 6: giữ đúng ba mức của đề; thêm đồng hồ AI01a; chạy lại chỉ khi kiểm thử trên đúng cấu hình và Ủy ban Quản trị AI ký | |
| Diễn tập: Charter mục AI tạo sinh (chép từ Ngày 12) ghi báo DPO trong 1 giờ, lệch quy tắc báo ngay; kiểm thử chưa gắn với định danh cấu hình (TD-08 thử c6 khi sản xuất chạy c7) | `capstone/van-hanh/charter-v0.md` mục AI tạo sinh và Bảo đảm và sự cố; `capstone/khung-ai/chinh-sach-genai.md` chép từ fork Ngày 12 | |
| Diễn tập (`ngay-13/lab-13.md`): chỉ số lộ dữ liệu đo hằng ngày, chỉ số thay đổi có duyệt đo hằng tháng, đều quá chậm để ngăn TD-07 | Đã ghi đề xuất vào Charter mục Bảo đảm và sự cố | `capstone/van-hanh/kpi.csv` chưa sửa: phần của Nguyên, đã bàn giao, sửa trước 23:59 |
