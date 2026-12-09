"""Weg 3, R1: Prüft, ob jede Wand LoadBearing und IsExternal im Pset_WallCommon gesetzt hat."""

import csv
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.element

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "models" / "tuwien_custom.ifc"
OUT = ROOT / "testset" / "results" / "weg3" / "r1_data_quality.csv"

model = ifcopenshell.open(MODEL)
rows = []
for wall in model.by_type("IfcWall"):  # schließt Subtypen wie IfcWallStandardCase ein
    pset = ifcopenshell.util.element.get_psets(wall).get("Pset_WallCommon", {})
    ok = pset.get("LoadBearing") is not None and pset.get("IsExternal") is not None
    rows.append((wall.GlobalId, "ok" if ok else "missing"))

OUT.parent.mkdir(parents=True, exist_ok=True)
with OUT.open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["guid", "status"])
    writer.writerows(rows)

print(f"{len(rows)} Wände geprüft, {sum(s == 'ok' for _, s in rows)} ok -> {OUT}")
