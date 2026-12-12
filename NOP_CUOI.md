# Hồ sơ nộp cuối — Nhom53

**Repo nhóm:** [K5-L2A-DAY26-Nhom53-SequenceTrackingID](https://github.com/dai1504/K5-L2A-DAY26-Nhom53-SequenceTrackingID)

Mỗi thành viên tự nộp cùng link repo trên LMS bằng tài khoản cá nhân. Việc nộp LMS không thể kiểm chứng từ workspace; nhóm đã thông báo sẽ tự thực hiện.

| STT | Thành viên | MSSV | Khúc frame | Báo cáo |
| ---: | --- | --- | --- | --- |
| 1 | Nguyễn Thanh Thản | 2A202603202 | 0–4 | `report/team/2A202603202_NguyenThanhThan.md` |
| 2 | Phan Thanh Hào | 2A202603165 | 4–9 | `report/team/2A202603165_PhanThanhHao.md` |
| 3 | Đào Quang Tuấn | 2A202603194 | 9–15 | `report/team/2A202603194_DaoQuangTuan.md` |
| 4 | Nguyễn Đại | 2A202603072 | 15–24 | `report/team/2A202603072_NguyenDai.md` |

## Hiện vật trong repo

- Phase 1: `nop_bai/p1/goc/1.json`…`4.json`, `nop_bai/p1/1.json`…`4.json`, `nop_bai/p1/nhom.json`. Commit mốc Phase 1: `0f08296`; không sửa Phase 1 sau mốc này.
- Phase 2: `nop_bai/p2/goc/1.json`…`4.json`, `nop_bai/p2/1.json`…`4.json`, `nop_bai/p2/nhom.json`.
- Hồ sơ: `TEAM.md`, `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`, `report/team/group_report.md` và bốn báo cáo cá nhân.
- Dữ liệu đề gốc: `cvat/d26_nhom_backup.zip`, `data/NOTICE.md`.

## Kiểm tra cuối

- Phase 1: 557 Shape trên 25 frame, 0 bất đồng ở frame gối.
- Phase 2: 34 Track, 557 cuboid đang hiện, 34 ID số nguyên dương duy nhất, 0 trùng ID trong cùng frame, 0 bất đồng ở frame gối, 0 cảnh báo kích thước trên ngưỡng 15% sau quyết định nhóm.
- `python3 tools/kiem_tra.py --phase 2 --so-nguoi 4`: **0 lỗi**. Các cảnh báo về ZIP làm việc nằm ngoài `cvat/`; `.gitignore` loại các ZIP này khỏi commit.
- Bản ghép backup `nhom_p2.zip` đã kiểm tra CRC hợp lệ và giữ cục bộ, không commit theo `SUBMISSION.md`.

## Giới hạn chứng cứ

Project không có bốn bản gán độc lập tại frame 0 và 12, nên báo cáo chỉ ghi kiểm tra hồi cứu bản Phase 1 cuối: 22 và 29 cuboid. Không có bằng chứng xác nhận đã nộp link trên LMS; nhóm tự thực hiện bước đó.
