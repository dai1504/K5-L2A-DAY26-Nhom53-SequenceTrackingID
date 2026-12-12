# Team — Nhom53

## Thông tin nhóm

- Tên nhóm: Nhom53
- Lớp / Level: K5-L2A
- Repo nhóm: `K5-L2A-DAY26-Nhom53-SequenceTrackingID`
- Email thành viên: chưa được cung cấp; bổ sung nếu lớp yêu cầu.

## Phân công CVAT

STT khớp với tên tệp `<STT>.json`. Bốn task `P1` đã được tạo từ `cvat/d26_nhom_backup.zip` trên CVAT đang chạy ở máy chủ (phiên bản 2.82.0). Cả nhóm cùng hiệu chỉnh frame 0 và 12, sau đó gán Phase 1 trong khúc được giao. Hai người liền kề cùng làm frame gối để kiểm tra thống nhất trước khi ghép.

| STT | Họ tên | MSSV | Khúc (frame) | CVAT P1 task / job | Frame gối | Vai trò |
| --: | ------ | ---- | ------------ | ------------------ | --------- | ------- |
| 1 | Nguyễn Thanh Thản | 2A202603202 | 0–4 | #46 / #46 | 4 với người 2 | Trưởng nhóm: quản lý repo, ghép Phase 1/2 |
| 2 | Phan Thanh Hào | 2A202603165 | 4–9 | #47 / #47 | 4 với người 1; 9 với người 3 | Giữ guideline và `QUYET_DINH.md` |
| 3 | Đào Quang Tuấn | 2A202603194 | 9–15 | #48 / #48 | 9 với người 2; 15 với người 4 | Giữ `SO_ID.csv` |
| 4 | Nguyễn Đại | 2A202603072 | 15–24 | #49 / #49 | 15 với người 3 | QC: giữ `KIEM_CHEO.md`, tổng hợp báo cáo, kiểm hướng/kích thước |

Mỗi task được nhập từ cùng backup và có một job gồm frame 0–24. Chỉ gán nhãn trong khúc được giao (ngoài hai frame hiệu chỉnh 0 và 12). Các tên task đã ghi STT, họ tên và khúc frame. Assignee CVAT sẽ được gắn sau khi có username riêng của từng thành viên.

Nếu mỗi người dùng ZIP chia sẵn trong [`chia_task/`](chia_task/README.md) trên CVAT riêng, frame trong task cá nhân bắt đầu lại từ 0. Sau khi xuất `annotations.json` Phase 1, chạy `tools/chuyen_frame_p1.py` theo STT để đổi về frame gốc trước khi nộp và ghép.

Các task chuẩn bị Phase 2 từ bản Phase 1 đã chốt trên CVAT máy Đại: **#57 Thản (0–4), #58 Hào (4–9), #59 Tuấn (9–15), #60 Đại (15–24)**. Bộ ZIP tương ứng và biên bản kiểm tra ở [`chia_task/p2/README.md`](chia_task/p2/README.md). Bản xuất Phase 2 được nhóm cung cấp riêng; các task chuẩn bị không thay thế bản gốc cá nhân.

## Sản phẩm từng thành viên

| STT | Phase 1: cuboid | Phase 2: tracking và `gid` | Báo cáo cá nhân |
| --: | --------------- | --------------------------- | --------------- |
| 1 | `nop_bai/p1/1.json`, `nop_bai/p1/goc/1.json` | `nop_bai/p2/1.json`, `nop_bai/p2/goc/1.json` | `report/team/2A202603202_NguyenThanhThan.md` |
| 2 | `nop_bai/p1/2.json`, `nop_bai/p1/goc/2.json` | `nop_bai/p2/2.json`, `nop_bai/p2/goc/2.json` | `report/team/2A202603165_PhanThanhHao.md` |
| 3 | `nop_bai/p1/3.json`, `nop_bai/p1/goc/3.json` | `nop_bai/p2/3.json`, `nop_bai/p2/goc/3.json` | `report/team/2A202603194_DaoQuangTuan.md` |
| 4 | `nop_bai/p1/4.json`, `nop_bai/p1/goc/4.json` | `nop_bai/p2/4.json`, `nop_bai/p2/goc/4.json` | `report/team/2A202603072_NguyenDai.md` |

Giữ nguyên các tệp trong `goc/` sau khi xuất lần đầu. Bản `<STT>.json` ở ngoài `goc/` là bản cập nhật sau kiểm chéo.

## Bàn giao theo phase

1. **P1:** Gán cuboid dạng Shape trong khúc; đúng 5 lớp và quy tắc trong [GUIDELINE.md](GUIDELINE.md). Để trống `gid`. Xuất JSON cá nhân và giữ bản gốc.
2. **Kiểm chéo P1:** Người 1 kiểm người 2, người 2 kiểm người 3, người 3 kiểm người 4, người 4 kiểm người 1. Ghi vấn đề cụ thể vào `KIEM_CHEO.md`; hai người liên quan cùng xử lý frame gối. Trưởng nhóm ghép và chốt `nop_bai/p1/nhom.json`.
3. **P2:** Mỗi người tạo task `P2` từ bản ghép P1, nối khối thành Track trong khúc. Người 1 cấp `gid` trước; người sau kế thừa `gid` ở frame gối rồi mới cấp số mới, cập nhật `SO_ID.csv`. Xuất JSON cá nhân và giữ bản gốc.
4. **Kiểm chéo P2:** Rà ID ở frame 4, 9, 15 và toàn khúc; trưởng nhóm ghép `--track`, xử lý các dòng bất đồng và chốt `nop_bai/p2/nhom.json`.
5. **Báo cáo:** Mỗi người tự ghi đóng góp trong tệp cá nhân. Người 4 tổng hợp báo cáo nhóm từ sổ quyết định, sổ ID, kiểm chéo và số liệu ghép thực tế.

Thao tác CVAT, lệnh ghép và mốc nộp chi tiết: [HUONG_DAN.md](HUONG_DAN.md), [CHECKPOINTS.md](CHECKPOINTS.md), [SUBMISSION.md](SUBMISSION.md).
