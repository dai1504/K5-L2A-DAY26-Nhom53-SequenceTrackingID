# Hồ sơ Phase 1–2 — Đào Quang Tuấn

> Bản tổng hợp từ dữ liệu và quyết định đã lưu; thành viên cần đọc và xác nhận phần thao tác cá nhân.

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

ZIP `daoquangtuan.zip` có 29 Track; 28 ID dạng chữ và một Track thiếu ID. `GUIDELINE.md` yêu cầu `gid` số nguyên dương. Bản sau kiểm chéo có 30 Track và 200 cuboid đang hiện trên frame 9–15; Track tăng vì đồng bộ Car ở frame 9 đã được nhóm giữ từ bản Hào. Nhóm nối ID theo frame 9 và 15 trong bảng 34 ID, rồi ghép còn 0 bất đồng.

Ca khó là các Pedestrian đứng gần nhau ở frame gối: đổi ID chữ sang số theo thứ tự tên có thể tráo vật. Bảng `chia_task/p2/DE_XUAT_ID.csv` lưu Track nguồn, ID cục bộ và ID nhóm đã xác nhận để truy vết. Ở frame 15, nhóm dùng hình học đã chốt trong Phase 1 và bỏ một Pedestrian ít điểm chỉ có trong bản Tuấn.

## Thành viên tự xác nhận trước khi nộp

- Nêu các frame và vật đã tự gán trực tiếp trên CVAT, cùng các bước sửa đã thực hiện sau kiểm chéo.
- Xác nhận bản trong `goc/3.json` đúng là bản gốc cá nhân trước sửa và không chứa nhãn được tạo thay bằng công cụ.
- Nêu kết quả kiểm chéo với người ở frame gối, dẫn đến dòng đã được hai người xác nhận trong `KIEM_CHEO.md` và `QUYET_DINH.md`.
- Ghi một ca khó thực tế, cách quyết định lớp/kích thước/hướng và điều học được. Chỉ ghi những gì bản thân đã thực hiện.

**Nguồn báo cáo:** Tệp CVAT và quyết định nhóm. Chưa có nhật ký thao tác trực tiếp hoặc lời tự thuật của Tuấn; thành viên cần đọc và xác nhận trước khi tự nộp theo `RULES.md`.
