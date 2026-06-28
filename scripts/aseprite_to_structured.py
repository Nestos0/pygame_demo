"""Convert Aseprite JSON sprite sheet to structured format.

Usage:
    python scripts/aseprite_to_structured.py ships-hero.json
    python scripts/aseprite_to_structured.py ships-enemy.json
"""

import json, re, sys
from pathlib import Path

def parse_hero_key(key):
    m = re.match(r"Ships-\((\w+)\)-(\d+)-(\w+)(?:-(\d+))?", key)
    if not m:
        return None
    entity, variant, anim, frame_idx = m.groups()
    return entity, int(variant), anim, int(frame_idx) if frame_idx is not None else 0

def parse_enemy_key(key):
    m = re.match(r"Ships \((\w+)\) (\d+)", key)
    if not m:
        return None
    entity, idx = m.groups()
    return entity, int(idx) - 1, "main", 0

PARSERS = [parse_hero_key, parse_enemy_key]

def convert(in_path, out_path=None):
    data = json.loads(Path(in_path).read_text())
    frames = data.get("frames", {})
    meta = data.get("meta", {})

    if not frames:
        print("No frames found")
        return

    entities = {}
    defaults = None

    for key, fdata in frames.items():
        parsed = None
        for p in PARSERS:
            parsed = p(key)
            if parsed:
                break
        if not parsed:
            print(f"Skipping unrecognized key: {key}")
            continue

        entity, variant, anim, frame_idx = parsed
        frame = fdata["frame"]

        if defaults is None:
            defaults = {
                "w": frame["w"],
                "h": frame["h"],
                "rotated": fdata.get("rotated", False),
                "trimmed": fdata.get("trimmed", False),
                "duration": fdata.get("duration", 100),
                "spriteSourceSize": fdata.get("spriteSourceSize", {"x": 0, "y": 0, "w": frame["w"], "h": frame["h"]}),
                "sourceSize": fdata.get("sourceSize", {"w": frame["w"], "h": frame["h"]}),
            }

        entities.setdefault(entity, {})
        variants = entities[entity].setdefault("variants", [])
        while len(variants) <= variant:
            variants.append({"id": len(variants), "anims": {}})
        anims = variants[variant]["anims"]
        anims.setdefault(anim, []).append({"x": frame["x"], "y": frame["y"]})

    out = {"defaults": defaults, "entities": {}}
    for ename in sorted(entities):
        out["entities"][ename] = entities[ename]["variants"]

    meta_out = {}
    for mkey in ("app", "version", "format", "size", "scale", "layers"):
        if mkey in meta:
            meta_out[mkey] = meta[mkey]
    if meta_out:
        out["meta"] = meta_out

    out_path = out_path or in_path
    Path(out_path).write_text(json.dumps(out, indent=2) + "\n")
    print(f"Written {out_path}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    convert(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
