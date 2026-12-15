# G2 — Khảo sát nhận thức an toàn thông tin và thử nghiệm can thiệp đào tạo
Nhóm 22 — bản thực hành giữa kỳ. Sử dụng Python 3, không cần cài thư viện ngoài. Moodle lab chưa được dựng hoặc kiểm chứng trong gói này.

## Chạy thử tại thư mục gốc
```bash
python -m unittest discover -s tests -v
python src/xu_ly_khao_sat.py data/sample/xuat_mau/truoc.csv data/sample/xuat_mau/sau.csv
python src/xu_ly_khao_sat.py data/sample/xuat_mau/truoc.csv data/sample/xuat_mau/sau_thieu_cau_LOI.csv
```
Lệnh thứ hai ghi 36 dòng vào `data/ket_qua/ghep_truoc_sau.csv`. Lệnh thứ ba phải báo lỗi và thoát mã 1; tệp đầu ra cũ (nếu có) không được sử dụng làm kết quả của lần chạy lỗi.

## Cấu trúc
- `data/sample/`: ngân hàng 12 câu XML/GIFT, bảng truy nguồn, mẫu đồng ý và CSV giả lập theo mẫu thầy.
- `src/`, `tests/`: xử lý CSV chuẩn hóa và kiểm thử.
- `docs/`: thiết kế bài học và ma trận truy vết.
- `deploy/`: hướng dẫn cấu hình Moodle dự kiến.
- `evidence/`: log chạy kiểm thử thực tế.

Chỉ dùng dữ liệu giả lập cho thử nghiệm kỹ thuật. Không kết luận hiệu quả đào tạo. Chưa có ảnh Moodle, backup .mbz, xuất Moodle thật hoặc khảo sát người thật. Câu hỏi và mẫu đồng ý cần GV duyệt trước khi sử dụng thật. Mã và tài liệu có hỗ trợ AI; sinh viên cần tự đọc, chạy lại và kiểm chứng trước khi nộp.

## GitHub
Giải nén, chép các thư mục vào repo đã clone, kiểm tra `git status`, `git add .`, `git commit -m "G2 midterm: CSV processing and tests"`, `git push`. Sau khi kiểm tra báo cáo và commit, tạo `git tag giua-ky` và `git push origin giua-ky` nếu chưa có tag. Không đẩy file mật khẩu/ánh xạ nội bộ hoặc dữ liệu người thật.

## Bổ sung bản tiến độ 70% (ước tính)
- `deploy/bai_hoc.html`: nội dung Page để dán vào Moodle; `deploy/cau_hinh_khoa_hoc.json`: bản thiết kế cấu hình, không phải tệp import Moodle.
- `deploy/tao_tai_khoan_mau.py`: tạo 3 tài khoản và bảng ánh xạ riêng trong `data/noi_bo/` (đã gitignore); chỉ chạy khi chuẩn bị lab.
- `src/chuan_hoa_va_tong_hop.py`: chuẩn hóa bảng trung gian đã gắn mã giả theo nội dung phương án trong XML, ghép và thống kê mô tả. Không đọc trực tiếp định dạng xuất Moodle chưa xác nhận.
- `.github/workflows/kiem_thu.yml`: cấu hình CI sẵn; cần push để xác nhận CI trên GitHub.

```bash
python -m unittest discover -s tests -v
python -m src.chuan_hoa_va_tong_hop chuan-hoa data/sample/xuat_mau/truoc_noi_dung.csv data/ket_qua/truoc_chuan_hoa.csv
python -m src.chuan_hoa_va_tong_hop tong-hop data/sample/xuat_mau/truoc.csv data/sample/xuat_mau/sau.csv data/ket_qua
```

Kết quả kiểm thử cục bộ: 12/12 đạt; 36 dòng ghép, 26/36 và 31/36 đúng theo XML. Số liệu giả lập, không dùng kết luận can thiệp. Tệp tổng hợp không chứa họ tên, email, username. Tiến độ 70% là tự ước tính khối lượng, không phải tỷ lệ FR đã nghiệm thu. Các bước import, vận hành Moodle, xuất dữ liệu thực tế và phê duyệt nghiên cứu đang thực hiện; chưa có URL lab hoặc bằng chứng CI từ GitHub.
