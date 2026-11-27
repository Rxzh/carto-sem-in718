"""Write configs.json from the artifact DB dump.
Usage: python3 tools/dump_configs.py <dir with configs/*.json saved by ArtifactData list out_dir>
The automatic draft is left out; every named configuration is kept (the starred one, or the one named "latest", opens by default).
"""
import json, sys, pathlib, datetime
src = pathlib.Path(sys.argv[1]); out = {}
for f in sorted((src / "configs").glob("*.json")):
    doc = json.loads(f.read_text()); d = doc.get("data", doc)
    if f.stem == "draft" or not isinstance(d, dict) or "diff" not in d: continue
    out[f.stem] = {k: d[k] for k in ("name", "ts", "diff", "isDefault") if k in d}
dst = pathlib.Path(__file__).resolve().parent.parent / "configs.json"
dst.write_text(json.dumps({"source": "artifact DB collection 'configs' of https://claude.ai/artifact/DwAa4wLCoCLtWKDrwPCiGX",
                           "dumped": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"), "configs": out}, ensure_ascii=False, separators=(",", ":")))
for k, v in out.items(): print(k, v["name"], datetime.datetime.fromtimestamp(v["ts"] / 1000), len(v["diff"]["gb"]), "arcs", len(v["diff"]["tiles"]), "tiles", "★" if v.get("isDefault") else "")
