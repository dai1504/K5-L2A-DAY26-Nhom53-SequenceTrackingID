# Sổ quyết định Phase 1 — Nhom53

Ngày 12/12/2026, nhóm đã thống nhất áp dụng toàn bộ phương án hòa giải dưới đây sau khi các cặp phụ trách frame gối: Thản – Hào (frame 4), Hào – Tuấn (frame 9), Tuấn – Đại (frame 15) cùng kiểm trực quan trên CVAT. Bản gốc cá nhân trong `nop_bai/p1/goc/` được giữ nguyên; các thay đổi nằm ở bản sau kiểm chéo `nop_bai/p1/<số>.json`. Bảng dưới tóm tắt 24 thao tác xử lý 25 dòng khác biệt.

| # | Frame, vật | Bất đồng | Quyết định đã áp dụng | Xác nhận |
|---:|---|---|---|---|
| 1 | Frame 4, ba Pedestrian và một Car/Van | Kích thước khác quá 15%; xe khác lớp Car/Van. | Dùng khối Hào ở frame 4 cho cả hai bản sau kiểm chéo, gồm lớp Van cho xe. | Thản và Hào cùng kiểm trên CVAT ngày 12/12/2026. |
| 2 | Frame 4, sáu khối chỉ một phía gán | Thản có Pedestrian 3 điểm; Hào có 2 Car, 2 Pedestrian, 1 Truck. | Bỏ khối 3 điểm; giữ năm khối Hào gán và đồng bộ sang bản Thản sau kiểm chéo. | Thản và Hào. |
| 3 | Frame 9, hai khối chỉ một phía gán | Car Hào 16 điểm; Pedestrian Tuấn 3 điểm. | Giữ Car, đồng bộ sang Tuấn; bỏ Pedestrian 3 điểm. | Hào và Tuấn. |
| 4 | Frame 15, 11 cặp lệch kích thước và một khối chỉ Tuấn gán | Khối Tuấn khác kích thước Đại; Pedestrian Tuấn có 5 điểm. | Dùng 11 khối Đại ở frame 15 cho cả hai bản sau kiểm chéo; bỏ Pedestrian 5 điểm. | Tuấn và Đại. |
| 5 | Frame 0 và 12, hiệu chỉnh chung | Không có bốn bản gán độc lập trong tệp đã nhận. | Kiểm tra hồi cứu bản nhóm cuối: frame 0 có 22 khối, frame 12 có 29 khối; không suy ra bất đồng trước hiệu chỉnh. | Xem mục *Chuẩn tham chiếu frame 0 và 12* bên dưới. |

Kết quả ghép lại: `nop_bai/p1/nhom.json` có **557 Shape trên 25 frame**; `khac_biet_p1.csv` còn **0 dòng**. Phép kiểm tự động đếm **0 khối dưới 10 điểm LiDAR** trong bản nhóm. Dữ liệu dùng hệ tọa độ cố định, nên không đo phạm vi 40 m từ gốc (0, 0).

## Chuẩn tham chiếu frame 0 và 12

Frame 0 và 12 là hai frame cả nhóm dùng để thống nhất cách gán trước khi chia khúc. Bảng dưới là kích thước trung vị (dài × rộng × cao, m) theo lớp trong bản nhóm cuối `nop_bai/p1/nhom.json`, kèm khoảng nhỏ nhất – lớn nhất trong ngoặc. Nhóm dùng các giá trị này làm chuẩn để đối chiếu khi kiểm chéo frame gối (ngưỡng lệch kích thước 15%, hướng 15°).

| Lớp | Frame 0: số khối, kích thước trung vị | Frame 12: số khối, kích thước trung vị |
|---|---|---|
| Car | 3 khối; 3,73 × 1,81 × 1,45 (dài 3,48–3,73) | 4 khối; 3,79 × 1,69 × 1,59 (dài 3,45–4,20) |
| Van | — | 1 khối; 4,45 × 1,84 × 2,00 |
| Truck | — | 1 khối; 12,00 × 2,50 × 3,10 |
| Cyclist | 2 khối; 1,64 × 0,82 × 1,49 | 2 khối; 1,62 × 0,56 × 1,56 |
| Pedestrian | 17 khối; 1,01 × 0,70 × 1,81 | 21 khối; 0,65 × 0,59 × 1,69 |

Quy ước rút ra từ hai frame này và áp dụng cho cả chuỗi:

- Chỉ gán vật có ít nhất 10 điểm LiDAR trong khối; khối dưới ngưỡng bị bỏ khi kiểm chéo (các khối 3 và 5 điểm ở frame 4, 9, 15).
- Xe thùng cao khoảng 2 m gán `Van`, không gán `Car` (áp dụng cho xe tranh chấp ở frame 4 và `gid=3` ở Phase 2).
- Người đi xe đạp và xe được gán chung một khối `Cyclist`; xe đạp dựng bên đường không gán.
- Đáy khối đặt chạm điểm mặt đường; hướng khối theo chiều di chuyển hoặc trục dài của thân xe.

Giới hạn: các con số trên lấy từ bản nhóm cuối. Repo không lưu bốn bản gán độc lập ở frame 0 và 12, nên không có số liệu bất đồng trước hiệu chỉnh cho hai frame này.

## Quyết định Phase 2

Ngày 12/12/2026, cả nhóm (Thản, Hào, Tuấn, Đại) đã kiểm trên CVAT và thống nhất phương án **34 ID** trong `chia_task/p2/DE_XUAT_ID.csv`, gồm bốn cặp cần kiểm tại frame 4, 9 và 15. Nhóm xác nhận `gid=3` là **Van** trên toàn Track; bản Phase 1 giữ nguyên lớp Car ở frame 0–3 như đã nộp.

Các bản xuất gốc Phase 2 được lưu nguyên trạng nhãn/ID tại `nop_bai/p2/goc/` sau khi đổi frame cục bộ sang frame nhóm. Bốn bản `nop_bai/p2/<số>.json` được đồng bộ theo 34 ID đã xác nhận và cuboid Phase 1 đã chốt. Bản nhóm `nop_bai/p2/nhom.json` ghép bằng `tools/ghep.py --track`, có 34 Track và 550 cuboid đang hiện; `khac_biet_p2.csv` có **0 dòng**. Quy trình ghép kỹ thuật và sai lệch tâm so với nguồn Track nằm ở `chia_task/p2/GHEP_P2_KIEM_TRA.csv`.

Nhóm xác nhận đã xem trên CVAT và đồng ý dùng kích thước trung vị trong `chia_task/p2/DE_XUAT_KICH_THUOC.csv` cho 20 Track có biến động lớn. Bản trước chỉnh được giữ ở `chia_task/p2/de_xuat/nhom_truoc_on_dinh_kich_thuoc.json`; 27 cảnh báo trước chỉnh ở `chia_task/p2/QC_KICH_THUOC_TRUOC.csv`. Sau chỉnh, `chia_task/p2/QC_KICH_THUOC.csv` còn **0 cảnh báo** trên ngưỡng 15% so với trung vị. Bản Phase 1 giữ nguyên.

Nhóm xác nhận ba khoảng vắng mặt rồi tái xuất hiện — `gid=18` ở frame 6, `gid=23` và `gid=30` ở frame 7 — là vật rời vùng gán, nên giữ `Outside` tại các frame đó. Bản nhóm có tổng 27 keyframe `Outside` và 0 keyframe `Occluded`.

## Hiệu chỉnh Phase 2 sau khi rà soát LiDAR và ảnh camera

- GID 4 còn ở mép trái ảnh frame 13 nên đặt `truncated=có`. Từ frame 14 người đi xe đạp đã ra khỏi ảnh, dù LiDAR còn điểm. Đặt `Outside` tại frame 14. Không gán chiếc xe đạp dựng bên đường.
- GID 8 có 54 điểm trong hình chiếu đáy ở frame 22, chỉ còn 8 điểm ở frame 23 và không tái xuất hiện. Chuyển `Outside` từ frame 24 về 23. Hai thay đổi này giảm số khối đang hiện từ 557 xuống 550, giữ đủ 34 GID.
- Ước lượng lại cao độ đáy ở đoạn 16–19 cho các GID 3, 5–9, 12–16, 18, 20–22 và 32–34 theo điểm mặt đường, các frame liền kề và mức thay đổi cao độ trong vùng. Giữ kích thước theo track.
- GID 28 có chiều rộng 1,175 m và dải điểm cao khoảng 3 m ở đoạn cuối. Tạm giữ lớp Car theo bản gốc, chỉnh đáy theo frame, dùng chiều cao 3,07 m trên cả track và đánh dấu `uncertain=có`. Cần xác minh lại lớp và biên vật thể trên CVAT vì có thể lẫn điểm nền.
- Kiểm tra lại 550 khối đang hiện, mỗi khối có ít nhất 10 điểm. Không còn khối có từ 3 điểm vượt đỉnh hoặc dưới đáy quá 8 cm trong vùng kiểm tra theo trục khối (mở rộng 3,35 m mỗi phía theo chiều cao). Đây là phép sàng lọc hình học. Chưa có tọa độ xe theo frame để xác minh khoảng cách 40 m hay ma trận hiệu chuẩn để đối chiếu mọi khối với ảnh.
