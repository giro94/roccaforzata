#!/usr/bin/env python3
"""Crea map.json per il gioco da un file esportato da OpenStreetMap.

Uso:
  python3 aggiorna_mappa.py                 # scarica l'ultima versione e crea map.json
  python3 aggiorna_mappa.py scaricato.json  # usa un file già scaricato
"""
import json, sys, urllib.request
URL = "https://api.openstreetmap.org/api/0.6/map.json?bbox=17.381,40.432,17.401,40.4425"
KEEP = {"name", "highway", "building", "building:levels", "height", "leisure", "landuse", "natural", "barrier",
        "amenity", "place", "historic", "surface", "width", "lanes", "oneway", "area", "type"}

if len(sys.argv) > 1:
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
else:
    req = urllib.request.Request(URL, headers={"User-Agent": "gioco-roccaforzata/1.0"})
    raw = json.load(urllib.request.urlopen(req, timeout=60))
out = []
# contorni degli edifici con cortile: non hanno tag propri, ma servono
rings = {m["ref"] for e in raw["elements"] if e["type"] == "relation"
         and {"building", "leisure", "landuse"} & e.get("tags", {}).keys()
         for m in e.get("members", []) if m["type"] == "way"}
for e in raw["elements"]:
    o = {"type": e["type"], "id": e["id"]}
    if e["type"] == "node":
        o["lat"], o["lon"] = round(e["lat"], 7), round(e["lon"], 7)
    elif e["type"] == "way":
        o["nodes"] = e["nodes"]
    else:
        o["members"] = [{k: m[k] for k in ("type", "ref", "role")} for m in e.get("members", [])]
    t = {k: v for k, v in e.get("tags", {}).items() if k in KEEP}
    if t:
        o["tags"] = t
    elif e["type"] != "node" and e["id"] not in rings:
        continue
    if e["type"] == "relation" and not {"building", "leisure", "landuse"} & t.keys():
        continue
    out.append(o)
used = {n for o in out if o["type"] == "way" for n in o["nodes"]}
out = [o for o in out if o["type"] != "node" or o["id"] in used or "tags" in o]
if sum(o["type"] == "way" and "highway" in o.get("tags", {}) for o in out) < 20:
    sys.exit("Troppe poche strade nel file: map.json non è stato cambiato.")
json.dump({"elements": out}, open("map.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"map.json creato: {len(out)} elementi")
