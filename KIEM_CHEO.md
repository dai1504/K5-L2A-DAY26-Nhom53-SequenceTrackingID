# Biên bản kiểm chéo Phase 1 — sau xác nhận của nhóm

Các dòng dưới đây được công cụ phát hiện khi ghép bốn tệp hiện hành. Người dùng xác nhận các cặp thành viên đã cùng xem trên CVAT và đồng ý toàn bộ phương án ngày 12/12/2026. Các bản sau kiểm chéo đã được cập nhật; bản gốc cá nhân giữ nguyên.

| Phase | Cặp cần kiểm | Frame | Lớp và vị trí (x, y) | Vấn đề | Trạng thái |
|---|---|---:|---|---|---|
| 1 | Thản ↔ Hào | 4 | Pedestrian (20.8, -9.2) | chỉ người 1 gán | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Car (31.9, 6.2) | chỉ người 2 gán | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Car (40.0, 6.1) | chỉ người 2 gán | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Pedestrian (21.8, 8.5) | chỉ người 2 gán | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Pedestrian (21.9, 8.0) | chỉ người 2 gán | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Truck (31.4, 0.4) | chỉ người 2 gán | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Pedestrian (34.6, -3.8) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Pedestrian (34.8, -5.3) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Pedestrian (34.9, -4.5) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Car (37.2, 3.5) | khác lớp: Car / Van | Đã xác nhận 12/12 |
| 1 | Thản ↔ Hào | 4 | Car (37.2, 3.5) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Hào ↔ Tuấn | 9 | Car (40.0, 6.1) | chỉ người 2 gán | Đã xác nhận 12/12 |
| 1 | Hào ↔ Tuấn | 9 | Pedestrian (52.0, -6.2) | chỉ người 3 gán | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (5.0, 43.0) | chỉ người 3 gán | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Van (27.3, 3.7) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (16.9, -5.0) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (16.5, -5.7) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (16.6, -6.4) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (16.6, -7.1) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (16.1, -8.0) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (30.9, -3.5) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (31.2, -4.2) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (31.2, -4.9) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Pedestrian (23.5, -8.8) | kích thước lệch quá 15% | Đã xác nhận 12/12 |
| 1 | Tuấn ↔ Đại | 15 | Car (-1.2, 11.8) | kích thước lệch quá 15% | Đã xác nhận 12/12 |

**Tổng:** 25 dòng; frame 4: 11, frame 9: 2, frame 15: 12. Tệp chi tiết máy đọc được: `chia_task/PHASE1_NEW_CONFLICTS.csv`. Đã áp dụng 24 thao tác cho 25 dòng khác biệt; một cặp có đồng thời lỗi lớp và kích thước. `khac_biet_p1.csv` sau ghép còn 0 dòng.
