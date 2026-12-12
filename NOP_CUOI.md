# Hồ sơ nộp cuối — Nhom53

**Repo nhóm:** [K5-L2A-DAY26-Nhom53-SequenceTrackingID](https://github.com/dai1504/K5-L2A-DAY26-Nhom53-SequenceTrackingID)

Mỗi thành viên tự nộp cùng link repo trên LMS bằng tài khoản cá nhân. Việc nộp LMS không thể kiểm chứng từ workspace; nhóm đã thông báo sẽ tự thực hiện.

| STT | Thành viên | MSSV | Khúc frame | Báo cáo |
| ---: | --- | --- | --- | --- |
| 1 | Nguyễn Thanh Thản | 2A202603202 | 0–4 | [Báo cáo cá nhân](report/team/2A202603202_NguyenThanhThan.md) |
| 2 | Phan Thanh Hào | 2A202603165 | 4–9 | [Báo cáo cá nhân](report/team/2A202603165_PhanThanhHao.md) |
| 3 | Đào Quang Tuấn | 2A202603194 | 9–15 | [Báo cáo cá nhân](report/team/2A202603194_DaoQuangTuan.md) |
| 4 | Nguyễn Đại | 2A202603072 | 15–24 | [Báo cáo cá nhân](report/team/2A202603072_NguyenDai.md) |

## Hiện vật trong repo

- Phase 1: `nop_bai/p1/goc/1.json`…`4.json`, `nop_bai/p1/1.json`…`4.json`, `nop_bai/p1/nhom.json`. Commit mốc Phase 1: `0f08296`; không sửa Phase 1 sau mốc này.
- Phase 2: `nop_bai/p2/goc/1.json`…`4.json`, `nop_bai/p2/1.json`…`4.json`, [nop_bai/p2/nhom.json](nop_bai/p2/nhom.json).
- Hồ sơ: [TEAM.md](TEAM.md), [QUYET_DINH.md](QUYET_DINH.md), [SO_ID.csv](SO_ID.csv), [KIEM_CHEO.md](KIEM_CHEO.md), [report/team/group_report.md](report/team/group_report.md) và bốn báo cáo cá nhân.
- Dữ liệu đề gốc: `cvat/d26_nhom_backup.zip`, `data/NOTICE.md`.

## Kiểm tra cuối

- Phase 1: 557 Shape trên 25 frame, 0 bất đồng ở frame gối.
- Phase 2: 34 Track, 550 cuboid đang hiện, 34 ID số nguyên dương duy nhất, 0 trùng ID trong cùng frame, 0 bất đồng ở frame gối, 0 cảnh báo lệch quá 15% so với kích thước trung vị của từng Track.
- Lần chạy lại `python tools/kiem_tra.py --phase 2 --so-nguoi 4` trên bản nộp cho kết quả **0 lỗi, 0 cảnh báo**.
- Ghép lại bốn tệp Phase 2 bằng `tools/ghep.py --track` cho kết quả JSON giống hệt bản nhóm. Tệp ZIP ghép lại đã qua kiểm tra CRC và được giữ ngoài repo theo [SUBMISSION.md](SUBMISSION.md).

## Đối chiếu kích thước Phase 2

[Guideline mục 4](GUIDELINE.md#4-tracking-phase-2) yêu cầu giữ nguyên kích thước theo Track. Với người đi bộ, chiều dài và chiều rộng có thể thay đổi tối đa 0,2 m theo bước chân. Phép kiểm ngưỡng 15% ở trên vẫn có thể bỏ qua thay đổi nhỏ hơn. Bảng dưới ghi lại các vị trí có thay đổi kích thước **trước khi sửa**.

| Hai frame liên tiếp | Xe có thay đổi kích thước (gid) | Người đi bộ có thay đổi chiều cao (gid) |
|---|---|---|
| 4 → 5 | 1, 2 | 11 |
| 9 → 10 | 1, 2, 23, 27 | 25, 26 |
| 15 → 16 | 2 | Không có |

Sau khi đối chiếu với dữ liệu LiDAR trong bản backup, nhóm đã thống nhất kích thước xe theo từng gid 1, 2, 23, 27 và chiều cao người đi bộ theo từng gid 11, 25, 26. Cao độ đáy được ước lượng theo từng frame. Ở các frame 16–20 của gid 1 và 17–24 của gid 27, không còn điểm LiDAR nào nằm trên mặt trên của khối trong phạm vi hình chiếu đáy. Lần rà soát tiếp theo đã chỉnh cao độ các track ở đoạn cuối và cập nhật mốc Outside cho GID 4, 8. Xem [biên bản](QUYET_DINH.md) để biết chi tiết. Kết quả dựa trên tọa độ 3D và một số ảnh camera, chưa được kiểm tra trực quan trên CVAT.

## Giới hạn chứng cứ

Project không có bốn bản gán độc lập tại frame 0 và 12, nên báo cáo chỉ ghi kiểm tra hồi cứu bản Phase 1 cuối: 22 và 29 cuboid. Không có bằng chứng xác nhận đã nộp link trên LMS; nhóm tự thực hiện bước đó.
