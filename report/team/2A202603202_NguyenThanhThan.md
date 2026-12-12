# Hồ sơ Phase 1–2 — Nguyễn Thanh Thản

> Báo cáo tổng hợp từ bản gốc cá nhân, kết quả kiểm chéo và sổ quyết định của nhóm.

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

## Kết luận

Bản gốc cá nhân và bản sau kiểm chéo được giữ riêng để truy vết. Trường hợp Car/Van ở frame 4 cho thấy việc thống nhất lớp phải đi cùng việc nối ID trên toàn chuỗi.

Nguồn đối chiếu: `nop_bai/p1/goc/`, `nop_bai/p2/goc/`, `KIEM_CHEO.md`, `QUYET_DINH.md` và `SO_ID.csv`. Không có nhật ký thao tác CVAT cá nhân trong các tệp đã nhận.
