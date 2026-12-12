"""Chia backup nhóm Phase 1 thành bốn task CVAT Phase 2 có sẵn Shape.

Chỉ cắt frame và đổi chỉ số frame; không tạo Track hoặc gid.
"""

import argparse
import json
import zipfile
from copy import copy, deepcopy
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
ASSIGNMENTS = (
    (1, "NguyenThanhThan", 0, 4),
    (2, "PhanThanhHao", 4, 9),
    (3, "DaoQuangTuan", 9, 15),
    (4, "NguyenDai", 15, 24),
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vao", type=Path, default=ROOT / "nhom_p1.zip")
    parser.add_argument("--ra", type=Path, default=ROOT / "chia_task/p2")
    args = parser.parse_args()

    expected = json.loads((ROOT / "nop_bai/p1/nhom.json").read_text(encoding="utf-8"))[0]
    args.ra.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.vao) as source:
        names = set(source.namelist())
        required = {"task.json", "annotations.json", "data/manifest.jsonl"}
        if not required <= names:
            parser.error(f"Backup thiếu {required - names}")
        task = json.loads(source.read("task.json"))
        annotation = json.loads(source.read("annotations.json"))[0]
        if annotation.get("tracks") or annotation.get("shapes") != expected.get("shapes"):
            parser.error("Backup vào không khớp nop_bai/p1/nhom.json hoặc đã có Track")
        if task["data"]["start_frame"] != 0 or task["data"]["stop_frame"] != 24:
            parser.error("Backup vào phải có đủ frame 0–24")

        manifest = source.read("data/manifest.jsonl").decode("utf-8").splitlines()
        for number, name, first, last in ASSIGNMENTS:
            output = args.ra / f"D26-Nhom53-P2-{number}-{name}-f{first:02d}-{last:02d}.zip"
            assigned = deepcopy(task)
            assigned["name"] = f"D26-N53-P2-{number:02d}-{name}-f{first:02d}-{last:02d}"
            assigned["data"]["start_frame"] = 0
            assigned["data"]["stop_frame"] = last - first
            assigned["jobs"] = [dict(task["jobs"][0], start_frame=0, stop_frame=last - first)]

            selected = deepcopy(annotation)
            selected["shapes"] = [
                dict(deepcopy(shape), frame=shape["frame"] - first)
                for shape in annotation["shapes"] if first <= shape["frame"] <= last
            ]
            selected["tracks"] = []
            selected["tags"] = []

            selected_manifest = manifest[:2] + [
                line for line in manifest[2:]
                if first <= int(Path(json.loads(line)["name"]).stem) <= last
            ]
            selected_frames = {f"{frame:06d}" for frame in range(first, last + 1)}
            with zipfile.ZipFile(output, "w") as target:
                for entry in source.infolist():
                    path = entry.filename
                    if path.startswith("data/pointcloud/") and Path(path).stem not in selected_frames:
                        continue
                    if path.startswith("data/related_images/") and path.split("/")[2].split("_")[0] not in selected_frames:
                        continue
                    payload = (
                        json.dumps(assigned, ensure_ascii=False).encode("utf-8")
                        if path == "task.json" else
                        json.dumps([selected], ensure_ascii=False).encode("utf-8")
                        if path == "annotations.json" else
                        ("\n".join(selected_manifest) + "\n").encode("utf-8")
                        if path == "data/manifest.jsonl" else source.read(path)
                    )
                    target.writestr(copy(entry), payload)
            print(f"{output}: frame {first}–{last}, {len(selected['shapes'])} Shape")


if __name__ == "__main__":
    main()
