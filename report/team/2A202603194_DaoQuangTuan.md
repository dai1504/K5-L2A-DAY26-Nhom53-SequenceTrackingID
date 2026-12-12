# Hồ sơ Phase 1–2 — Đào Quang Tuấn

> Báo cáo tổng hợp từ bản gốc cá nhân, kết quả kiểm chéo và sổ quyết định của nhóm.

## Thông tin

- Họ tên: Đào Quang Tuấn
- MSSV: 2A202603194
- STT: 3; khúc frame: 9–15
- Vai trò theo `TEAM.md`: Giữ sổ ID.

## Bằng chứng dữ liệu đang lưu

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json` có 201 Shape.
- Bản sau kiểm chéo đang lưu: `nop_bai/p1/3.json`.
- ZIP `daoquangtuan.zip` có 29 Track Phase 2; bản gốc sau đổi frame cục bộ nằm ở `nop_bai/p2/goc/3.json`, bản sau kiểm chéo ở `nop_bai/p2/3.json`. Nhóm đã thống nhất ID ở frame 9 và 15; bản ghép còn 0 bất đồng.

## Kết quả Phase 2

ZIP `daoquangtuan.zip` có 29 Track; 28 ID dạng chữ và một Track thiếu ID. `GUIDELINE.md` yêu cầu `gid` số nguyên dương. Bản sau kiểm chéo có 30 Track và 198 cuboid đang hiện trên frame 9–15 sau khi đặt Outside cho GID 4 từ frame 14. Số Track tăng vì đồng bộ Car ở frame 9 đã được nhóm giữ từ bản Hào. Nhóm nối ID theo frame 9 và 15 trong bảng 34 ID, rồi ghép còn 0 bất đồng.

Ca khó là các Pedestrian đứng gần nhau ở frame gối: đổi ID chữ sang số theo thứ tự tên có thể tráo vật. Bảng `chia_task/p2/DE_XUAT_ID.csv` lưu Track nguồn, ID cục bộ và ID nhóm đã xác nhận để truy vết. Ở frame 15, nhóm dùng hình học đã chốt trong Phase 1 và bỏ một Pedestrian ít điểm chỉ có trong bản Tuấn.

## Kết luận

Đổi ID chữ sang ID số được thực hiện theo vật tương ứng ở frame gối, thay vì đổi theo thứ tự tên. Bản gốc được giữ để đối chiếu với 30 Track sau kiểm chéo.

Nguồn đối chiếu: `nop_bai/p1/goc/`, `nop_bai/p2/goc/`, `KIEM_CHEO.md`, `QUYET_DINH.md` và `SO_ID.csv`. Không có nhật ký thao tác CVAT cá nhân trong các tệp đã nhận.
