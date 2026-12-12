# Báo cáo nhóm — Day 26, Nhom53

## 1. Thông tin nhóm

Nhom53, lớp K5-L2A, gồm bốn thành viên. Tên, MSSV, vai trò và khúc frame ở [TEAM.md](../../TEAM.md). Chuỗi có 25 frame (0–24); các khúc 0–4, 4–9, 9–15, 15–24 gối nhau một frame.

## 2. Dữ liệu và quy trình Phase 1

Bản gốc cá nhân trong `nop_bai/p1/goc/` có lần lượt **110 / 163 / 201 / 161 Shape**. ZIP mới của Hào được dùng cho frame 4–9. Đại xác nhận ZIP mới của khúc 15–24 do chính Đại tự gán; **161 keyframe cuboid đang hiện** trong 28 Track được chuyển thành **161 Shape**, không tạo khối nội suy.

Ngày 12/12/2026, sau khi các cặp phụ trách frame gối: Thản – Hào (frame 4), Hào – Tuấn (frame 9), Tuấn – Đại (frame 15) cùng kiểm trên CVAT, nhóm đã thống nhất phương án xử lý toàn bộ 25 bất đồng của hai ZIP mới. Bản gốc cá nhân được giữ nguyên; chỉ bản sau kiểm chéo `nop_bai/p1/<số>.json` được đồng bộ. Quyết định và trạng thái kiểm chéo ở `QUYET_DINH.md`, `KIEM_CHEO.md`.

## 3. Số liệu bất đồng

| Lần ghép | Frame 4 | Frame 9 | Frame 15 | Tổng |
|---|---:|---:|---:|---:|
| Các bản gốc đầu tiên | 20 | 13 | 31 | 64 |
| Hai ZIP mới, trước xử lý | 11 | 2 | 12 | 25 |
| Sau khi áp dụng quyết định nhóm | 0 | 0 | 0 | 0 |

Hai mươi lăm dòng gồm 15 lệch kích thước trên 15%, 9 khối chỉ một phía gán và 1 khác lớp `Car`/`Van`. Có **24 thao tác** vì một cặp frame 4 vừa khác lớp vừa khác kích thước. Bản `nop_bai/p1/nhom.json` sau ghép có **557 Shape trên 25 frame, 0 Track**. Kiểm điểm LiDAR trong cuboid cho thấy **0 khối dưới 10 điểm**. `tools/kiem_tra.py --phase 1 --so-nguoi 4` báo **0 lỗi cấu trúc**.

Dữ liệu đã được chuyển sang hệ tọa độ cố định. Vì vậy không thể đánh giá điều kiện cách xe 40 m bằng khoảng cách từ cuboid tới gốc (0, 0); cần xác định vị trí xe từng frame hoặc kiểm trực quan phù hợp.

## 4. Ba ca khó ở frame gối

1. **Frame 4, Car/Van gần (37,2; 3,5):** Hai người khác lớp và kích thước. Nhóm xác nhận dùng `Van` và khối của Hào trong bản sau kiểm chéo.
2. **Frame 9, hai khối chỉ một phía gán:** Giữ Car Hào có 16 điểm LiDAR, đồng bộ sang Tuấn; bỏ Pedestrian Tuấn chỉ có 3 điểm.
3. **Frame 15, Tuấn – Đại:** 11 cặp lệch kích thước được thống nhất theo khối Đại; bỏ Pedestrian Tuấn chỉ có 5 điểm.

Chi tiết từng nhóm bất đồng và người xác nhận nằm trong bảng của `QUYET_DINH.md` và `KIEM_CHEO.md`.

## 5. Phân công và nguồn báo cáo

`TEAM.md` ghi vai trò và khúc frame của từng thành viên. Bốn báo cáo cá nhân theo MSSV trình bày dữ liệu gốc, kết quả kiểm chéo và ca khó có bằng chứng trong các tệp đã nhận. Project không có nhật ký thao tác CVAT độc lập của từng người; báo cáo không suy đoán các bước không được ghi nhận.

## 6. Bàn giao Phase 1

Bản Phase 1 sau kiểm chéo nằm trong `nop_bai/p1/`; bốn bản gốc cá nhân ở `nop_bai/p1/goc/`. Đã tạo commit `Phase 1` (`0f08296`) và push lên nhánh `main` của fork nhóm công khai ngày 12/12/2026.

## 7. Kết quả kỹ thuật Phase 2

Bốn bản xuất gốc Phase 2 từ `thannt.zip`, `hao-track.zip`, `daoquangtuan.zip`, `dai-new.zip` được lưu trong `nop_bai/p2/goc/`, với lần lượt **22 / 30 / 29 / 28 Track**. Bản gốc của Thản thiếu `gid`; Tuấn dùng ID chữ ở 28 Track và thiếu ID ở một Track; Hào và Đại có ID số trong khúc nhưng chưa dùng ID chung. Danh sách kiểm tra trước xử lý có **108 cảnh báo** tại frame 4/9/15, tương ứng **40 / 28 / 40** dòng (`chia_task/p2/khac_biet_hao_track.csv`).

Nhóm xác nhận đã kiểm trên CVAT và đồng ý phương án **34 ID** trong `chia_task/p2/DE_XUAT_ID.csv`. Nhóm cũng xác nhận xe `gid=3` là **Van** trên toàn Track, dùng kích thước trung vị cho 20 Track có biến động lớn, và giữ `Outside` tại ba khoảng vắng mặt ở `gid=18/23/30`. Chi tiết quyết định ở `QUYET_DINH.md`, trạng thái kiểm chéo ở `KIEM_CHEO.md`.

Bản nhóm cuối trong `nop_bai/p2/nhom.json` có **34 Track và 550 cuboid đang hiện trên 25 frame**, không trùng `gid` trong cùng frame. `SO_ID.csv` có 34 dòng; `khac_biet_p2.csv` còn **0 dòng**; kiểm tra kích thước trên ngưỡng 15% còn **0 cảnh báo**. Bản có **27 mốc Outside, 0 mốc Occluded**. `python3 tools/kiem_tra.py --phase 2 --so-nguoi 4` báo **0 lỗi và 0 cảnh báo**. Sau khi kiểm tra lại ảnh và LiDAR, GID 4 và 8 kết thúc sớm hơn. Chi tiết và giới hạn của lần hiệu chỉnh này được ghi tại `QUYET_DINH.md`.

## 8. Kiểm tra hồi cứu frame 0 và 12

Frame 0 và 12 được dùng làm chuẩn tham chiếu chung (kích thước trung vị theo lớp và các quy ước gán ghi ở mục *Chuẩn tham chiếu frame 0 và 12* trong `QUYET_DINH.md`). Từ `nop_bai/p1/nhom.json`, frame **0** có **22 cuboid**: 3 Car, 2 Cyclist, 17 Pedestrian. Frame **12** có **29 cuboid**: 4 Car, 1 Van, 1 Truck, 2 Cyclist, 21 Pedestrian. Các số này là kiểm tra hồi cứu bản nhóm cuối; trong dữ liệu đã nhận **không có bốn bản gán độc lập ở hai frame này**, nên không thể tính mức bất đồng trước hiệu chỉnh hoặc khẳng định một buổi hiệu chỉnh chung đã diễn ra.

## 9. Kết luận và nộp bài

Phase 1 có 557 Shape, 0 bất đồng sau kiểm chéo. Phase 2 có 34 Track, 550 cuboid đang hiện, 34 dòng `SO_ID.csv`, 0 bất đồng khi ghép và 0 cảnh báo kích thước trên ngưỡng 15% sau quyết định của nhóm. Bản gốc cá nhân hai phase được giữ riêng; các tệp ZIP làm việc không nằm trong commit. Repo nhóm đã có hiện vật Phase 1, Phase 2 và năm báo cáo. Theo `SUBMISSION.md`, mỗi thành viên vẫn phải nộp link repo trên LMS bằng tài khoản cá nhân; không có bằng chứng LMS trong workspace này.
