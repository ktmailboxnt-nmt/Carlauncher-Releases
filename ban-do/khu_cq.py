# Đổi các khu cơ quan (GeoJSON dòng của osmium) thành GeoJSON gọn: chỉ giữ loại khu + tên.
import json, sys
out = []
for line in open(sys.argv[1], encoding="utf-8"):
    line = line.strip("\x1e\n ")
    if not line: continue
    f = json.loads(line); p = f.get("properties") or {}
    a = p.get("amenity")
    if a in ("police", "townhall", "courthouse", "fire_station", "prison"): k = a
    elif p.get("office") == "government" or p.get("landuse") == "government" or p.get("government"): k = "government"
    elif p.get("landuse") == "military" or p.get("military"): k = "military"
    else: continue
    out.append({"type": "Feature", "geometry": f["geometry"],
                "properties": {"kind": k, "name": p.get("name:vi") or p.get("name") or ""}})
json.dump({"type": "FeatureCollection", "features": out}, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False)
from collections import Counter
print(len(out), "khu:", dict(Counter(x["properties"]["kind"] for x in out)))
