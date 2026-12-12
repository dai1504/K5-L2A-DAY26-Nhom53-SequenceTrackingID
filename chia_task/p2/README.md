# Bàn giao Phase 2 — Nhom53

Bốn ZIP `D26-Nhom53-P2-*.zip` trong thư mục này được cắt từ bản Phase 1 đã chốt. Mỗi ZIP có point cloud, ảnh camera và Shape của đoạn được giao. Thành viên nhập ZIP bằng **CVAT → Create task from backup**, rồi tự nối Shape thành Track, gán `gid` và kiểm tra trên point cloud/ảnh. Các ZIP này chưa có Track hoặc `gid`.

| STT | Thành viên | Frame nhóm | ZIP chuẩn bị | Task trên CVAT máy Đại |
| ---: | --- | --- | --- | --- |
| 1 | Nguyễn Thanh Thản | 0–4 | `D26-Nhom53-P2-1-NguyenThanhThan-f00-04.zip` | #57 |
| 2 | Phan Thanh Hào | 4–9 | `D26-Nhom53-P2-2-PhanThanhHao-f04-09.zip` | #58 |
| 3 | Đào Quang Tuấn | 9–15 | `D26-Nhom53-P2-3-DaoQuangTuan-f09-15.zip` | #59 |
| 4 | Nguyễn Đại | 15–24 | `D26-Nhom53-P2-4-NguyenDai-f15-24.zip` | #60; task thử cũ #56 |

## Kiểm tra bốn ZIP hiện có

| ZIP cũ | Kết quả kiểm tra | Việc cần làm trên CVAT |
| --- | --- | --- |
| `thannt.zip` | Có 22 Track, chưa Track nào có `gid` | Thản đối chiếu Shape P1 đã chốt, cấp `gid` số nguyên dương cho từng Track, kiểm frame 4 với Hào. |
| `PhanThanhHao-new.zip` | Có 163 Shape, không có Track hoặc `gid` | Hào nối Shape thành Track, cấp `gid` kế thừa ở frame 4 và bàn giao ID ở frame 9. |
| `daoquangtuan.zip` | Có 29 Track; 28 `gid` dạng chữ như `Car_01`, một Track thiếu `gid` | Tuấn kiểm lại Track, đổi sang `gid` số nguyên dương theo sổ ID nhóm, thống nhất frame 9 và 15. |
| `dai-new.zip` | Có 28 Track với `gid` 1–28 trong đoạn 15–24 | Đại kiểm lại Track trên bản P1 đã chốt và thống nhất ID ở frame 15 với Tuấn; không tự coi ID cục bộ là ID toàn chuỗi. |

**Cập nhật `hao-track.zip`:** Bản mới có 30 Track, không còn Shape rời; cả 30 Track có `gid` số nguyên dương riêng. Có 163 khối đang hiện ở frame nhóm 4–9, tương ứng đủ 163 khối Phase 1 đã chốt, đúng lớp và tâm lệch không quá 0,3 m. Tuy nhiên ID chưa được thống nhất với Thản ở frame 4 và Tuấn ở frame 9. `khac_biet_hao_track.csv` là danh sách cảnh báo khi thay ZIP cũ của Hào bằng bản mới: 40 ở frame 4, 28 ở frame 9, 40 ở frame 15. Số cảnh báo tăng chủ yếu vì bản mới đã có ID nên kiểm tra phát hiện thêm các cặp ID không khớp; không có nghĩa hình học của Hào xấu đi.

Các ZIP cũ là bản làm việc, **chưa đủ để ghép/nộp Phase 2**. Nhóm cần thống nhất ID lần lượt từ frame 0 đến 24. Vật tiếp diễn qua frame gối phải giữ một `gid`; vật mới nhận ID chưa dùng. Dùng `Outside` khi rời vùng gán, `Occluded` khi bị che hẳn nhưng vẫn còn trong chuỗi, theo `GUIDELINE.md`.

Tệp `khac_biet_zip_cu.csv` là danh sách kiểm tra tự động từ bốn ZIP cũ: 78 cảnh báo tại frame gối (11 ở frame 4, 27 ở frame 9, 40 ở frame 15), trong đó 53 cảnh báo khác/thiếu `gid`. Ghép cặp theo vị trí trong vùng đông vật thể có thể nhầm, nên các thành viên cần xem trực quan từng dòng trước khi quyết định. Tệp này không phải nhãn Phase 2 hoặc biên bản đã giải quyết.

Sau khi mỗi người hoàn tất và tự xuất backup Phase 2, giữ bản gốc đầu tiên trong `nop_bai/p2/goc/`. Có thể dùng `python3 tools/chuyen_frame_p2.py --stt N --vao <backup.zip>` để đổi frame cục bộ về frame nhóm; công cụ chỉ đổi chỉ số frame, không sửa nhãn hay ID và từ chối ghi đè bản gốc. Ghi quyết định ID vào `SO_ID.csv`, kiểm chéo frame 4/9/15 vào `KIEM_CHEO.md`, sau đó ghép và chạy `python3 tools/kiem_tra.py --phase 2 --so-nguoi 4`.

## Trạng thái sau xác nhận ID

Người dùng xác nhận nhóm đã kiểm trực quan và đồng ý phương án 34 ID trong `DE_XUAT_ID.csv`, đồng thời xác nhận `gid=3` dùng lớp Van ở Phase 2. Bốn bản gốc đã được lưu tại `nop_bai/p2/goc/`; bản sau kiểm chéo và bản ghép ở `nop_bai/p2/`. `khac_biet_p2.csv` hiện có 0 dòng, `SO_ID.csv` có 34 dòng, công cụ kiểm tra Phase 2 báo 0 lỗi cấu trúc. Bản nhóm có 557 cuboid đang hiện trên 25 frame.

Nhóm đã xác nhận dùng kích thước trung vị trong `DE_XUAT_KICH_THUOC.csv` cho 20 Track; `QC_KICH_THUOC_TRUOC.csv` lưu 27 cảnh báo trước chỉnh, còn `QC_KICH_THUOC.csv` sau chỉnh có 0 cảnh báo. Ba Track tái xuất hiện sau một frame vắng mặt là `gid=18` (frame 5→7), `gid=23` (6→8) và `gid=30` (6→8); nhóm xác nhận đó là vật rời vùng, nên giữ `Outside` tại frame giữa. Bản nhóm có 27 mốc `Outside`, 0 mốc `Occluded`.
