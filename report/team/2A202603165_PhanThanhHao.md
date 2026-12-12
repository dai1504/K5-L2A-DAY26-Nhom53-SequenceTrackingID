# Hồ sơ Phase 1–2 — Phan Thanh Hào

> Báo cáo tổng hợp từ bản gốc cá nhân, kết quả kiểm chéo và sổ quyết định của nhóm.

## Thông tin

- Họ tên: Phan Thanh Hào
- MSSV: 2A202603165
- STT: 2; khúc frame: 4–9
- Vai trò theo `TEAM.md`: Giữ guideline và sổ quyết định.

## Bằng chứng dữ liệu đang lưu

- Bản gốc cá nhân: `nop_bai/p1/goc/2.json` có 163 Shape.
- Bản sau kiểm chéo đang lưu: `nop_bai/p1/2.json`.
- ZIP Phase 1 mới của Hào có 163 Shape. ZIP Phase 2 `hao-track.zip` có 30 Track; bản gốc sau đổi frame cục bộ nằm ở `nop_bai/p2/goc/2.json`, bản sau kiểm chéo ở `nop_bai/p2/2.json`. Nhóm đã thống nhất ID tại frame 4 và 9; bản ghép còn 0 bất đồng.

## Kết quả Phase 2

ZIP `hao-track.zip` có 30 Track với `gid` số riêng, không còn Shape rời. Trên frame 4–9 có 163 cuboid đang hiện; số lượng và lớp khớp bản Phase 1 đã chốt, tâm các cặp tương ứng lệch không quá 0,3 m. Tuy vậy ID cục bộ 1–30 chưa khớp với Thản và Tuấn ở frame gối. Sau khi nhóm xác nhận bảng 34 ID, bản sau kiểm chéo còn 0 bất đồng tại frame 4 và 9.

Ca khó ở frame 9 là một Car chỉ có trong bản Hào và một Pedestrian ít điểm chỉ có trong bản Tuấn. Nhóm đã chốt giữ Car, bỏ Pedestrian. Kết quả cho thấy Track đầy đủ trong một khúc chưa bảo đảm ID đúng khi ghép chuỗi; cần bàn giao ID ở hai đầu đoạn.

## Kết luận

Bản mới của Hào giải quyết việc tạo Track trong khúc; phần kiểm chéo ở frame 4 và 9 giúp nối các ID cục bộ sang sổ ID chung mà không làm mất 163 cuboid của đoạn.

Nguồn đối chiếu: `nop_bai/p1/goc/`, `nop_bai/p2/goc/`, `KIEM_CHEO.md`, `QUYET_DINH.md` và `SO_ID.csv`. Không có nhật ký thao tác CVAT cá nhân trong các tệp đã nhận.
