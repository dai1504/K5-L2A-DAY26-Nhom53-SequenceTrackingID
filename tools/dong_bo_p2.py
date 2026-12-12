"""Đồng bộ bốn bản sau kiểm chéo từ Track nhóm đã được xác nhận.

Không sửa các bản gốc trong nop_bai/p2/goc/.
"""

import json
from collections import defaultdict
from pathlib import Path

from ghep import CHIA, _tao_track_shapes, doc, khoi


ROOT = Path(__file__).resolve().parent.parent


def main():
    group = doc(ROOT / "nop_bai/p2/nhom.json")
    tracks = {next(a["value"] for a in t["attributes"] if a["name"] == "gid"): t
              for t in group["tracks"]}
    rows = khoi(group, 24)
    for person, (first, last) in enumerate(CHIA[4], 1):
        by_gid = defaultdict(dict)
        for row in rows:
            if first <= row["frame"] <= last:
                by_gid[row["gid"]][row["frame"]] = row
        result = {"version": 0, "tags": [], "shapes": [], "tracks": [], "intervals": []}
        for gid, frames in sorted(by_gid.items(), key=lambda item: int(item[0])):
            original = tracks[gid]
            result["tracks"].append({
                "label": original["label"],
                "frame": min(frames),
                "group": 0,
                "source": "manual",
                "shapes": _tao_track_shapes(frames, last),
                "elements": [],
                "attributes": [{"name": "gid", "value": gid}],
            })
        output = ROOT / f"nop_bai/p2/{person}.json"
        output.write_text(json.dumps([result], ensure_ascii=False), encoding="utf-8")
        print(f"{output}: {len(result['tracks'])} Track")


if __name__ == "__main__":
    main()
