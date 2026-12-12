"""Đổi frame cục bộ của CVAT backup P2 sang frame 0–24 của nhóm.

Chỉ đổi chỉ số frame; không tạo/sửa cuboid, Track hoặc gid.
"""

import argparse
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
RANGES = {1: (0, 4), 2: (4, 9), 3: (9, 15), 4: (15, 24)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stt", type=int, choices=RANGES, required=True)
    parser.add_argument("--vao", type=Path, required=True)
    args = parser.parse_args()
    first, last = RANGES[args.stt]

    if zipfile.is_zipfile(args.vao):
        with zipfile.ZipFile(args.vao) as source:
            if "annotations.json" not in source.namelist():
                parser.error("ZIP thiếu annotations.json")
            data = json.loads(source.read("annotations.json"))
    else:
        data = json.loads(args.vao.read_text(encoding="utf-8-sig"))
    doc = data[0] if isinstance(data, list) and data else data
    if not isinstance(doc, dict) or not isinstance(doc.get("shapes"), list) or not isinstance(doc.get("tracks"), list):
        parser.error("Đầu vào không phải CVAT annotations.json")
    if doc.get("tags") or not (doc["shapes"] or doc["tracks"]):
        parser.error("P2 cần cuboid/Track và không nhận tag")

    frames = [shape["frame"] for shape in doc["shapes"]]
    frames += [track["frame"] for track in doc["tracks"]]
    frames += [shape["frame"] for track in doc["tracks"] for shape in track["shapes"]]
    if any(not isinstance(frame, int) or not 0 <= frame <= last - first for frame in frames):
        parser.error(f"Đầu vào phải dùng frame cục bộ 0–{last - first}")
    for shape in doc["shapes"]:
        shape["frame"] += first
    for track in doc["tracks"]:
        track["frame"] += first
        for shape in track["shapes"]:
            shape["frame"] += first

    original = ROOT / f"nop_bai/p2/goc/{args.stt}.json"
    current = ROOT / f"nop_bai/p2/{args.stt}.json"
    if original.exists() or current.exists():
        parser.error(f"Đã có {current} hoặc {original}; không ghi đè bản gốc cá nhân")
    content = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    original.parent.mkdir(parents=True, exist_ok=True)
    original.write_text(content, encoding="utf-8")
    current.write_text(content, encoding="utf-8")
    print(f"Đã lưu {len(doc['tracks'])} Track và {len(doc['shapes'])} Shape vào frame {first}–{last}")


if __name__ == "__main__":
    main()
