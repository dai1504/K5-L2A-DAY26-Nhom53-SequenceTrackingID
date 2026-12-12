"""Ghép ID đã xác nhận của P2 với cuboid P1 đã chốt.

Chỉ ghép dữ liệu trong repo: không dự đoán vị trí, không tạo cuboid mới.
Mỗi cuboid P1 được ghép một-một với Track của người phụ trách frame đó.
"""

import csv
import json
import math
from collections import Counter, defaultdict
from pathlib import Path

from ghep import doc, khoi, _tao_track_shapes


ROOT = Path(__file__).resolve().parent.parent
OWNERS = {**{f: 1 for f in range(0, 4)},
          **{f: 2 for f in range(4, 10)},
          **{f: 3 for f in range(10, 15)},
          **{f: 4 for f in range(15, 25)}}
OUTPUT = ROOT / "nop_bai/p2/nhom.json"
AUDIT = ROOT / "chia_task/p2/GHEP_P2_KIEM_TRA.csv"


def main():
    p1 = doc(ROOT / "nop_bai/p1/nhom.json")
    people = [doc(ROOT / f"nop_bai/p2/{i}.json") for i in range(1, 5)]
    person_rows = [khoi(d, 24) for d in people]
    assigned = defaultdict(dict)
    audit = []

    for frame in range(25):
        person = OWNERS[frame]
        shapes = [s for s in p1["shapes"] if s["frame"] == frame]
        rows = [r for r in person_rows[person - 1] if r["frame"] == frame]
        candidates = sorted(
            (math.dist(s["points"][:3], r["p"][:3]), i, j)
            for i, s in enumerate(shapes) for j, r in enumerate(rows)
            if s["label"] == r["label"] and math.dist(s["points"][:2], r["p"][:2]) <= 2
        )
        used_shapes, used_rows = set(), set()
        for distance, i, j in candidates:
            if i in used_shapes or j in used_rows:
                continue
            if distance > 0.3:
                continue
            s, r = shapes[i], rows[j]
            if not r["gid"].isdigit() or int(r["gid"]) <= 0:
                raise ValueError(f"Frame {frame}: Track không có gid số")
            gid = int(r["gid"])
            if frame in assigned[gid]:
                raise ValueError(f"Frame {frame}: trùng gid {gid}")
            assigned[gid][frame] = dict(shape=s, p=s["points"], frame=frame, label=s["label"])
            audit.append(dict(frame=frame, nguoi=person, gid=gid, lop=s["label"],
                              sai_lech_tam_m=round(distance, 4), van_de=""))
            used_shapes.add(i)
            used_rows.add(j)
        if len(used_shapes) != len(shapes) or len(used_rows) != len(rows):
            raise ValueError(f"Frame {frame}: P1 {len(shapes)} khối, P2 {len(rows)} khối; "
                             f"khớp {len(used_shapes)}. Chưa thể ghép mà không có quyết định nhãn.")

    output = {"version": 0, "tags": [], "shapes": [], "tracks": [], "intervals": []}
    for gid, frames in sorted(assigned.items()):
        classes = Counter(r["label"] for r in frames.values())
        label = classes.most_common(1)[0][0]
        if len(classes) > 1:
            for frame, r in frames.items():
                if r["label"] != label:
                    for row in audit:
                        if row["frame"] == frame and row["gid"] == gid:
                            row["van_de"] = f"Lớp P1 {r['label']} → lớp Track {label}; cần xác nhận"
        output["tracks"].append({
            "label": label,
            "frame": min(frames),
            "group": 0,
            "source": "manual",
            "shapes": _tao_track_shapes(frames, 24),
            "elements": [],
            "attributes": [{"name": "gid", "value": str(gid)}],
        })

    if len(audit) != len(p1["shapes"]):
        raise ValueError("Số cuboid P2 khác P1")
    OUTPUT.write_text(json.dumps([output], ensure_ascii=False), encoding="utf-8")
    with AUDIT.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["frame", "nguoi", "gid", "lop", "sai_lech_tam_m", "van_de"])
        writer.writeheader()
        writer.writerows(audit)
    print(f"{len(output['tracks'])} Track, {len(audit)} cuboid từ P1; "
          f"{sum(bool(r['van_de']) for r in audit)} điểm đổi lớp cần xác nhận")


if __name__ == "__main__":
    main()
