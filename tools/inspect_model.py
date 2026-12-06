"""Print a quick overview of an IFC model.

Usage:
    python tools/inspect_model.py models/tuwien_custom.ifc
    python tools/inspect_model.py models/*.ifc --short     # one summary line per model

Shows: schema, storeys, number of elements per type, and which property sets
(Pset_*, custom) and quantity sets (Qto_*) are used, with how many elements carry them.
"""

import argparse
import sys
from collections import Counter
from pathlib import Path

import ifcopenshell
import ifcopenshell.util.unit

# The element types the tasks care about, in display order.
ELEMENT_TYPES = [
    "IfcWall",  # includes IfcWallStandardCase
    "IfcDoor",
    "IfcWindow",
    "IfcSlab",
    "IfcSpace",
    "IfcColumn",
    "IfcBeam",
    "IfcStair",
    "IfcRoof",
    "IfcCovering",
    "IfcFurnishingElement",
]


def storeys(model: ifcopenshell.file) -> list[tuple[str, float | None]]:
    """Return (name, elevation) for each storey, sorted by elevation."""
    result = [(s.Name or "(no name)", s.Elevation) for s in model.by_type("IfcBuildingStorey")]
    return sorted(result, key=lambda item: item[1] if item[1] is not None else float("inf"))


def element_counts(model: ifcopenshell.file) -> dict[str, int]:
    return {t: len(model.by_type(t)) for t in ELEMENT_TYPES}


def physical_elements(model: ifcopenshell.file) -> list:
    """All IfcElement except openings and other feature elements (voids, projections)."""
    return [e for e in model.by_type("IfcElement") if not e.is_a("IfcFeatureElement")]


def length_unit(model: ifcopenshell.file) -> str:
    """Name of the model's length unit and its factor to metres, e.g. 'CENTIMETRE (x0.01 m)'."""
    unit = ifcopenshell.util.unit.get_project_unit(model, "LENGTHUNIT")
    name = ifcopenshell.util.unit.get_full_unit_name(unit) if unit else "unknown"
    scale = ifcopenshell.util.unit.calculate_unit_scale(model)
    return f"{name} (x{scale:g} m)"


def property_set_usage(model: ifcopenshell.file) -> tuple[Counter, Counter]:
    """Count how many objects carry each property set and each quantity set.

    Sets attached to a type object (e.g. IfcWallType) are counted per type object.
    """
    psets: Counter = Counter()
    qtos: Counter = Counter()
    for rel in model.by_type("IfcRelDefinesByProperties"):
        definition = rel.RelatingPropertyDefinition
        if not definition.is_a("IfcPropertySetDefinition"):
            continue  # IfcPropertySetDefinitionSet (IFC4) is rare; skip it here
        target = qtos if definition.is_a("IfcElementQuantity") else psets
        target[definition.Name or "(no name)"] += len(rel.RelatedObjects)
    for type_object in model.by_type("IfcTypeObject"):
        for definition in type_object.HasPropertySets or []:
            target = qtos if definition.is_a("IfcElementQuantity") else psets
            target[f"{definition.Name or '(no name)'} [type]"] += 1
    return psets, qtos


def print_report(path: Path, top: int) -> None:
    model = ifcopenshell.open(str(path))
    print(f"\n=== {path.name} ===")
    print(f"Schema: {model.schema}")
    print(f"Length unit: {length_unit(model)}")

    print("\nStoreys (name, elevation):")
    for name, elevation in storeys(model):
        shown = f"{elevation:.2f}" if elevation is not None else "-"
        print(f"  {name:40} {shown:>10}")

    print("\nElements:")
    for ifc_type, count in element_counts(model).items():
        print(f"  {ifc_type:22} {count:6}")
    elements = physical_elements(model)
    print(f"  {'all elements':22} {len(elements):6}  (IfcElement without openings)")
    print("  most frequent classes:")
    for ifc_class, count in Counter(e.is_a() for e in elements).most_common(8):
        print(f"    {ifc_class:30} {count:6}")

    psets, qtos = property_set_usage(model)
    print(f"\nProperty sets ({len(psets)} different, top {top} by use):")
    for name, count in psets.most_common(top):
        print(f"  {name:50} {count:6}")
    print(f"\nQuantity sets ({len(qtos)} different):")
    for name, count in qtos.most_common():
        print(f"  {name:50} {count:6}")
    if not qtos:
        print("  (none)")


def print_short(path: Path) -> None:
    model = ifcopenshell.open(str(path))
    counts = element_counts(model)
    psets, qtos = property_set_usage(model)
    unit = length_unit(model).split()[0]
    print(
        f"{path.name:30} {model.schema:6} {unit:10} "
        f"storeys={len(model.by_type('IfcBuildingStorey')):2} "
        f"walls={counts['IfcWall']:4} doors={counts['IfcDoor']:4} windows={counts['IfcWindow']:4} "
        f"slabs={counts['IfcSlab']:3} spaces={counts['IfcSpace']:4} "
        f"psets={len(psets):3} qto_sets={len(qtos):2}"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description="Print an overview of IFC models.")
    parser.add_argument("files", nargs="+", type=Path, help="one or more .ifc files")
    parser.add_argument("--short", action="store_true", help="one summary line per model")
    parser.add_argument("--top", type=int, default=25, help="how many property sets to list")
    args = parser.parse_args()

    for path in args.files:
        if not path.is_file():
            print(f"Not found: {path} (did you run models/download_models.py?)")
            return 1
        if args.short:
            print_short(path)
        else:
            print_report(path, args.top)
    return 0


if __name__ == "__main__":
    sys.exit(main())
