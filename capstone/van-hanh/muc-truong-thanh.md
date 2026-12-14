# Mức trưởng thành governance của CaseCo · Nhóm Số Năm

> Tự chấm theo [handout 07](../../docs/handouts/07-tu-cham-capstone.md). Điểm 1–5. Mọi điểm từ 2 trở lên phải có bằng chứng là **đường dẫn tới một file trong repo** ("cho tôi xem"); không có file thì là 1.

- Ngày tự chấm: 2026-12-01.
- Phạm vi: các tài liệu nhóm đã có trong repo ở thời điểm tự chấm; các đường dẫn trong bảng được tính từ gốc repo.
- Nguyên tắc: mức 2 cần có người phụ trách và cách làm có thể lặp lại trong phạm vi đã thể hiện; mức 3 cần được ban hành và áp dụng chung; mức 4–5 cần bằng chứng đo lường và cải tiến. Yêu cầu thực hiện trong tương lai chưa chứng minh kiểm soát đã vận hành.

| Chiều | Điểm (1–5) | Bằng chứng (đường dẫn file) | Bước tiếp theo |
|---|---|---|---|
| Vai trò | 2 | `TEAM.md` ghi tài khoản, vai và nhiệm vụ của bảy thành viên; `ngay-02/lab-hoi-dong.md` xác định owner, steward và custodian dữ liệu chuyến đi, kèm RACI cho năm quyết định. Phân vai mới được thể hiện cho phiên lab và miền dữ liệu chuyến đi; chưa có danh mục phân quyền cho toàn bộ tài sản dữ liệu. | Trưởng văn phòng governance phối hợp các owner lập danh mục vai trò cho từng bảng dữ liệu, ghi rõ phạm vi thẩm quyền và người thay thế; trình ban hành và áp dụng thống nhất. |
| Cơ quan và quyết định | 2 | `ngay-02/lab-hoi-dong.md` có phần mở phiên về bốn tầng, kết luận và RACI đã đối chiếu với `capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md` và `capstone/quyet-dinh/0003-chia-se-doi-tac-bao-hiem.md`. Hai hồ sơ hiện do Chủ tịch hội đồng ký, có kết quả và ngày xem lại; lý do leo thang của A và B được ghi riêng. Chưa có quy chế do nhóm ban hành và áp dụng chung cho toàn bộ công ty. | Chủ tịch hội đồng hoàn thiện quy chế về thẩm quyền, nhịp họp và tín hiệu leo thang; đưa các quyết định vào một sổ theo dõi chung, phân công người kiểm tra điều kiện và cập nhật sau mỗi lần xem lại. |
| Chính sách và tiêu chuẩn | 1 | `capstone/chinh-sach/README.md` mới hướng dẫn bài về nhà; chưa có chính sách hoặc tiêu chuẩn do nhóm viết và phê duyệt. Các điều kiện riêng của MKT-07 chưa chứng minh có bộ quy tắc đã được ban hành. | Owner dữ liệu chuyến đi phối hợp DPO và steward xây dựng một chính sách sử dụng dữ liệu và một tiêu chuẩn đo được; trình đúng thẩm quyền, ghi người thi hành và lưu bằng chứng áp dụng thử. |
| Metadata và glossary | 1 | Chưa có file catalog, từ điển trường dữ liệu hoặc glossary do nhóm thống nhất trong repo. Việc nhắc đến các trường trong hồ sơ MKT-07 chưa chứng minh có định nghĩa được quản lý. | Steward lập glossary cho dữ liệu chuyến đi, làm rõ các khái niệm như tuyến lặp lại, chuyến đi sân bay và đồng ý nhận khuyến mãi; owner rà soát, xác nhận và quản lý phiên bản. |
| Chất lượng dữ liệu | 1 | `ngay-02/lab-hoi-dong.md` ghi nhận số liệu giả lập về số điện thoại sai định dạng; `capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md` yêu cầu kiểm tra E.164 và có ngưỡng 100% đối với danh sách gửi. Tuy nhiên, biên bản đang trả lại hồ sơ và repo chưa có quy trình được áp dụng hoặc báo cáo kiểm tra thực tế chứng minh việc thực hiện. | Steward phối hợp DE lập quy trình kiểm tra danh sách trước mỗi lần gửi, chạy thử và lưu một báo cáo gồm phạm vi kiểm tra, tỷ lệ đạt, bản ghi bị loại và cách xử lý; owner xác nhận kết quả trước khi sử dụng. |
| Bảo vệ dữ liệu cá nhân | 2 | `TEAM.md` phân công DPO; `ngay-02/lab-hoi-dong.md` ghi ý kiến tham vấn; hai file `capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md` và `capstone/quyet-dinh/0003-chia-se-doi-tac-bao-hiem.md` có bước rà soát pháp lý, phạm vi đồng ý và nhiệm vụ kiểm soát. Mới có cách rà soát ở cấp hồ sơ; chưa có hồ sơ đánh giá tác động, bằng chứng đồng ý hoặc kết quả kiểm thử quyền truy cập trong repo. | DPO hoàn thiện quy trình rà soát chung, xác định và xử lý các nghĩa vụ còn thiếu; phối hợp owner và DE lưu hồ sơ đánh giá tác động, bằng chứng đồng ý và kết quả kiểm thử trước khi xác nhận phương án đủ điều kiện triển khai. |

## Chiều ưu tiên nâng trước khi hết khóa

**Chất lượng dữ liệu, từ mức 1 lên mức 2.** Hồ sơ MKT-07 đã nêu vấn đề số điện thoại sai định dạng và nhu cầu lựa chọn đúng khách. Nhóm có thể bắt đầu bằng một quy trình kiểm tra có người phụ trách, cách xử lý sai lệch và báo cáo chạy thử lưu trong repo.

**Bằng chứng cần bổ sung:** một file quy trình kiểm tra do steward phụ trách và một file báo cáo chạy thử bằng dữ liệu giả lập, có ngưỡng chấp nhận, kết quả và xác nhận của owner. DE hỗ trợ thực hiện các bước kỹ thuật. Việc nâng điểm được thực hiện sau khi các bằng chứng này có thật và được rà soát.

## Giới hạn của bằng chứng hiện tại

- Biên bản `capstone/quyet-dinh/0002-sms-khuyen-mai-theo-tuyen.md` và RACI tại `ngay-02/lab-hoi-dong.md` đã thống nhất A là Chủ tịch hội đồng cho hồ sơ hiện tại. Phần A đang trả lại hồ sơ vì còn vấn đề pháp lý chưa xác minh; việc thống nhất tài liệu chưa chứng minh phạm vi đồng ý đã được xác nhận hoặc phương án đã đủ điều kiện triển khai.
- Phần B giữ kết quả từ chối phương án đổi danh sách lấy tiền. Phương án sửa đổi cần được xem xét riêng; việc Marketing rút khoản tiền chưa chứng minh đã đủ điều kiện chia sẻ.
- Phiếu quan sát trong file lab được điều chỉnh còn 9/10 điểm nháp, có ghi rõ vấn đề thẩm quyền cần đối chiếu lại khi bổ sung hồ sơ A. Bảng tự chấm trưởng thành này dựa trên bằng chứng trong repo và không sử dụng điểm quan sát để nâng mức trưởng thành.
- Số liệu tình huống, điều kiện phải thực hiện và ngày hẹn trong biên bản chưa chứng minh đã có báo cáo đo lường định kỳ hoặc vòng lặp cải tiến. Chưa có căn cứ chấm mức 4 hoặc 5 cho bất kỳ chiều nào.
