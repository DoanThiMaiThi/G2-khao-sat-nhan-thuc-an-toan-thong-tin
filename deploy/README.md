# Cấu hình Moodle lab (kế hoạch)
1. Xác nhận URL và phiên bản Moodle lab với GV; bật theo dõi hoàn thành.
2. Import XML vào Question bank; kiểm tra 12 idnumber. GIFT là phương án phụ, cần kiểm tra lại idnumber.
3. Tạo Quiz Phiếu trước và Phiếu sau, chọn cùng 12 câu từ ngân hàng, không sao chép. Hoàn thành khi nộp bài; không yêu cầu đạt điểm.
4. Tạo Page Bài học theo docs/bai_hoc.md. Restrict access theo hoàn thành Phiếu trước; Phiếu sau mở sau khi hoàn thành Page. Ẩn đáp án trước khi hoàn thành cả hai phiếu.
5. Tạo/ghi danh 3 tài khoản giả lập ks01–ks03 trong lab; tệp mật khẩu và ánh xạ giữ nội bộ, không đưa lên GitHub.
6. Chạy bằng ba tài khoản, chụp ảnh các điều kiện và trạng thái; xuất CSV. Chuẩn hóa câu trả lời theo nội dung phương án gốc, không dùng chữ cái đã xáo trộn. Script hiện chỉ nhận CSV đã chuẩn hóa, chưa có bộ chuyển đổi xuất Moodle thật.
7. Sao lưu .mbz và ghi phiên bản, URL lab, cách khôi phục vào README khi đã thực hiện.

## Tệp đã chuẩn bị để cấu hình
- `cau_hinh_khoa_hoc.json`: danh sách hoạt động, 12 idnumber dùng chung và điều kiện mở. Đây là tài liệu thiết kế, không import JSON trực tiếp vào Moodle.
- `bai_hoc.html`: mở Page, chuyển trình soạn thảo sang HTML và dán nội dung.
- `python deploy/tao_tai_khoan_mau.py`: chạy ở thư mục gốc để tạo tệp Upload users và ánh xạ với mật khẩu ngẫu nhiên. Giữ riêng, không commit. Script không ghi đè tệp đã có.
- Với tệp xuất Moodle thực tế, chuyển dữ liệu sang bảng trung gian `ma_gia,ma_cau,noi_dung`, thay tài khoản bằng mã giả tại máy lab; dùng đúng nội dung phương án gốc, không dùng chữ cái hiển thị. Sau đó chạy module chuẩn hóa trong README.

## Checklist thực hiện trên lab
- [ ] Xác nhận địa chỉ và phiên bản Moodle lab; bật completion tracking.
- [ ] Import XML; so khớp idnumber với JSON.
- [ ] Tạo hai Quiz từ cùng ngân hàng; Page dùng HTML; cấu hình điều kiện mở theo JSON.
- [ ] Kiểm tra sinh viên chưa nộp phiếu trước không mở được Page; chưa xem Page không mở được phiếu sau.
- [ ] Tạo/ghi danh tài khoản giả; chạy đủ luồng; xuất CSV, chuẩn hóa và ghép.
- [ ] Lưu ảnh màn hình thật, tệp xuất đã mã giả, backup .mbz và URL lab.
