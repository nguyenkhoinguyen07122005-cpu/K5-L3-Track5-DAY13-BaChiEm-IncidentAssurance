# Thử niêm phong nhật ký (bài D)

Điểm kiểm ghi bằng `python cong-nghe/niem_phong.py --niem` vào `cong-nghe/diem-kiem.json`. Bốn bản sao tạo trong thư mục tạm ngoài repo (không đụng `du-lieu/`), rồi chạy `python cong-nghe/niem_phong.py --kiem cong-nghe/diem-kiem.json --tep BẢN_SAO`:

```text
== ban sao: giu (447 dong)
✓ Nhật ký chỉ được nối thêm so với điểm kiểm.
== ban sao: noi (448 dong)
✓ Nhật ký chỉ được nối thêm so với điểm kiểm.
== ban sao: cat (440 dong)
✗ Nhật ký bị cắt cụt: điểm kiểm ghi 447 dòng, nhật ký hiện chỉ còn 440 dòng.
== ban sao: sua (447 dong)
✗ Phần cũ đã bị sửa: đầu chuỗi băm của 447 dòng đầu không khớp điểm kiểm (có dòng trong phần cũ bị đổi, thêm hoặc xóa).
```

- giu: chép nguyên. noi: nối thêm một dòng giả ở cuối. cat: chỉ giữ 440 dòng đầu. sua: đổi dấu phẩy đầu tiên của dòng 201 thành dấu chấm phẩy.
- Nhân chứng: nhóm chưa trao điểm kiểm cho nhóm khác giữ. Niêm phong hiện chỉ có đầu chuỗi và gốc Merkle trong `cong-nghe/diem-kiem.json` do chính nhóm giữ, nên phát hiện được cắt cụt và sửa phần cũ khi đối chiếu với bản này, nhưng chưa chống được việc chính nhóm viết lại cả chuỗi rồi thay luôn `diem-kiem.json`. Muốn đóng giới hạn này, cần một bên thứ ba giữ bản sao điểm kiểm (chép vào `cong-nghe/nhan-chung/BaChiEm.json` trong fork của nhóm khác).
