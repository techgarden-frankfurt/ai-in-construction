"""Listet alle Räume (IfcSpace) ohne Raumnummer (Name) oder Bezeichnung (LongName)."""

import re
import sys
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.element

ROOT = Path(__file__).resolve().parent.parent
MODEL = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "models" / "tuwien_custom.ifc"

PLACEHOLDER = re.compile(r"^<.*>$")  # z. B. "<Raumnummer>", "<Raumname>"


def is_missing(value):
    """Fehlend = None, leer, nur Leerzeichen oder ein Platzhalter in spitzen Klammern."""
    if value is None:
        return True
    text = str(value).strip()
    return text == "" or bool(PLACEHOLDER.match(text))


def storey_of(space):
    """Geht die räumliche Hierarchie nach oben, bis ein IfcBuildingStorey kommt."""
    parent = ifcopenshell.util.element.get_aggregate(space) or ifcopenshell.util.element.get_container(space)
    while parent is not None and not parent.is_a("IfcBuildingStorey"):
        parent = ifcopenshell.util.element.get_aggregate(parent)
    return parent.Name if parent is not None else "-"


model = ifcopenshell.open(MODEL)
spaces = model.by_type("IfcSpace")
rows = [
    (s.GlobalId, storey_of(s), s.Name or "", s.LongName or "")
    for s in spaces
    if is_missing(s.Name) or is_missing(s.LongName)
]

header = ("GlobalId", "Geschoss", "Name", "LongName")
widths = [max(len(str(x)) for x in col) for col in zip(header, *rows)]
fmt = "  ".join(f"{{:<{w}}}" for w in widths)
print(fmt.format(*header))
print(fmt.format(*("-" * w for w in widths)))
for row in rows:
    print(fmt.format(*row))
print(f"\n{len(rows)} von {len(spaces)} Räumen ohne Name oder LongName.")
