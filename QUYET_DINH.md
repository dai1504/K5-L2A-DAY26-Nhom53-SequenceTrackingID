# Sổ quyết định Phase 1 — Nhom53

Ngày 12/12/2026, người dùng xác nhận đã cùng các cặp thành viên kiểm trực quan trên CVAT và đồng ý áp dụng toàn bộ phương án trong `chia_task/DE_XUAT_HOA_GIAI_P1.md`. Bản gốc cá nhân trong `nop_bai/p1/goc/` được giữ nguyên; các thay đổi nằm ở bản sau kiểm chéo `nop_bai/p1/<số>.json`. Nhật ký 24 thao tác xử lý 25 dòng khác biệt được lưu ở `chia_task/de_xuat_p1_hoa_giai/DE_XUAT_25.csv`.

| # | Frame, vật | Bất đồng | Quyết định đã áp dụng | Xác nhận |
|---:|---|---|---|---|
| 1 | Frame 4, ba Pedestrian và một Car/Van | Kích thước khác quá 15%; xe khác lớp Car/Van. | Dùng khối Hào ở frame 4 cho cả hai bản sau kiểm chéo, gồm lớp Van cho xe. | Người dùng xác nhận nhóm đã kiểm trên CVAT ngày 12/12/2026. |
| 2 | Frame 4, sáu khối chỉ một phía gán | Thản có Pedestrian 3 điểm; Hào có 2 Car, 2 Pedestrian, 1 Truck. | Bỏ khối 3 điểm; giữ năm khối Hào gán và đồng bộ sang bản Thản sau kiểm chéo. | Như trên. |
| 3 | Frame 9, hai khối chỉ một phía gán | Car Hào 16 điểm; Pedestrian Tuấn 3 điểm. | Giữ Car, đồng bộ sang Tuấn; bỏ Pedestrian 3 điểm. | Như trên. |
| 4 | Frame 15, 11 cặp lệch kích thước và một khối chỉ Tuấn gán | Khối Tuấn khác kích thước Đại; Pedestrian Tuấn có 5 điểm. | Dùng 11 khối Đại ở frame 15 cho cả hai bản sau kiểm chéo; bỏ Pedestrian 5 điểm. | Như trên. |
| 5 | Frame 0 và 12, hiệu chỉnh chung | Chưa có biên bản độc lập của cả bốn người trong tệp hiện có. | Chưa ghi nhận, không tự dựng quyết định. | Chờ nhóm bổ sung nếu đã thực hiện. |

Kết quả ghép lại: `nop_bai/p1/nhom.json` có **557 Shape trên 25 frame**; `khac_biet_p1.csv` còn **0 dòng**. Phép kiểm tự động đếm **0 khối dưới 10 điểm LiDAR** trong bản nhóm. Dữ liệu dùng hệ tọa độ cố định, nên không đo phạm vi 40 m từ gốc (0, 0).
