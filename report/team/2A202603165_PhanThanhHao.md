# Hồ sơ Phase 1–2 — Phan Thanh Hào

> Bản tổng hợp từ dữ liệu và quyết định đã lưu; thành viên cần đọc và xác nhận phần thao tác cá nhân.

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

## Thành viên tự xác nhận trước khi nộp

- Nêu các frame và vật đã tự gán trực tiếp trên CVAT, cùng các bước sửa đã thực hiện sau kiểm chéo.
- Xác nhận bản trong `goc/2.json` đúng là bản gốc cá nhân trước sửa và không chứa nhãn được tạo thay bằng công cụ.
- Nêu kết quả kiểm chéo với người ở frame gối, dẫn đến dòng đã được hai người xác nhận trong `KIEM_CHEO.md` và `QUYET_DINH.md`.
- Ghi một ca khó thực tế, cách quyết định lớp/kích thước/hướng và điều học được. Chỉ ghi những gì bản thân đã thực hiện.

**Nguồn báo cáo:** Tệp CVAT và quyết định nhóm. Chưa có nhật ký thao tác trực tiếp hoặc lời tự thuật của Hào; thành viên cần đọc và xác nhận trước khi tự nộp theo `RULES.md`.
