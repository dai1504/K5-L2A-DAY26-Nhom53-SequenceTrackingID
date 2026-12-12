# Hồ sơ Phase 1–2 — Nguyễn Thanh Thản

> Bản tổng hợp từ dữ liệu và quyết định đã lưu; thành viên cần đọc và xác nhận phần thao tác cá nhân.

## Thông tin

- Họ tên: Nguyễn Thanh Thản
- MSSV: 2A202603202
- STT: 1; khúc frame: 0–4
- Vai trò theo `TEAM.md`: Trưởng nhóm, quản lý repo và ghép bài.

## Bằng chứng dữ liệu đang lưu

- Bản gốc cá nhân: `nop_bai/p1/goc/1.json` có 110 Shape.
- Bản sau kiểm chéo đang lưu: `nop_bai/p1/1.json`.
- ZIP `thannt.zip` có 22 Track Phase 2; bản gốc sau đổi frame cục bộ nằm ở `nop_bai/p2/goc/1.json`, bản sau kiểm chéo ở `nop_bai/p2/1.json`. Nhóm đã thống nhất ID tại frame 4; bản ghép còn 0 bất đồng.

## Kết quả Phase 2

ZIP `thannt.zip` có 22 Track nhưng chưa có `gid`. Sau khi nhóm xác nhận bảng 34 ID, bản sau kiểm chéo có 27 Track trên frame 0–4 và 114 cuboid đang hiện theo Phase 1 đã chốt. Năm vật được đồng bộ thêm ở frame 4 từ bản Hào; bản gốc 22 Track vẫn giữ nguyên. `khac_biet_p2.csv` sau ghép còn 0 dòng.

Ca khó ở frame 4 là xe gần (37,2; 3,5): một bản ghi Car, bản kia ghi Van. Nhóm đã chốt Van trong Phase 1 và dùng Van cho Track `gid=3` xuyên chuỗi Phase 2. Dữ liệu cho thấy frame gối phải thống nhất sự có mặt của vật, lớp và ID, không thể chỉ nối Track trong một task riêng.

## Thành viên tự xác nhận trước khi nộp

- Nêu các frame và vật đã tự gán trực tiếp trên CVAT, cùng các bước sửa đã thực hiện sau kiểm chéo.
- Xác nhận bản trong `goc/1.json` đúng là bản gốc cá nhân trước sửa và không chứa nhãn được tạo thay bằng công cụ.
- Nêu kết quả kiểm chéo với người ở frame gối, dẫn đến dòng đã được hai người xác nhận trong `KIEM_CHEO.md` và `QUYET_DINH.md`.
- Ghi một ca khó thực tế, cách quyết định lớp/kích thước/hướng và điều học được. Chỉ ghi những gì bản thân đã thực hiện.

**Nguồn báo cáo:** Tệp CVAT và quyết định nhóm. Chưa có nhật ký thao tác trực tiếp hoặc lời tự thuật của Thản; thành viên cần đọc và xác nhận trước khi tự nộp theo `RULES.md`.
