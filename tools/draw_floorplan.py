"""Zeichnet einfache Grundrisse einzelner Geschosse als PNG.

Räume (IfcSpace) als Flächen mit LongName, Aufzug rot, Treppe/Stiegenhaus blau,
Wände als dünne Umrisslinien. Alle Bilder bekommen denselben Ausschnitt,
damit man die Geschosse direkt vergleichen kann.

Aufruf: python tools/draw_floorplan.py ["Floor 0=pfad.png" ...]
Benötigt: pip install -e ".[plots]"
"""

import sys
from pathlib import Path

import ifcopenshell
import ifcopenshell.geom
import ifcopenshell.util.element as ue
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from shapely.geometry import MultiPolygon, Polygon  # noqa: E402
from shapely.ops import unary_union  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "models" / "tuwien_custom.ifc"
DEFAULT_JOBS = {
    "Floor 0": ROOT / "testset" / "results" / "grundriss_eg.png",
    "Floor 1": ROOT / "testset" / "results" / "grundriss_og1.png",
}

SETTINGS = ifcopenshell.geom.settings()
SETTINGS.set("use-world-coords", True)


def footprint(element):
    """Projiziert das Dreiecksnetz eines Elements auf XY und vereinigt die Dreiecke."""
    try:
        shape = ifcopenshell.geom.create_shape(SETTINGS, element)
    except RuntimeError:
        return None
    verts = np.array(shape.geometry.verts).reshape(-1, 3)[:, :2]
    faces = np.array(shape.geometry.faces).reshape(-1, 3)
    tris = [Polygon(verts[f]) for f in faces]
    tris = [t for t in tris if t.area > 1e-6]  # senkrechte Flächen fallen beim Projizieren weg
    if not tris:
        return None
    return unary_union([t.buffer(1e-4) for t in tris]).buffer(-1e-4)


def wall_footprint(wall):
    """Wand selbst, oder – wenn sie nur aus Bauteilschichten besteht – deren Teile."""
    shape = footprint(wall) if wall.Representation else None
    if shape is None:
        parts = [footprint(p) for p in ue.get_decomposition(wall) if p.Representation]
        parts = [p for p in parts if p is not None]
        shape = unary_union(parts) if parts else None
    return shape


def polygons(geom):
    if geom is None or geom.is_empty:
        return []
    if isinstance(geom, Polygon):
        return [geom]
    if isinstance(geom, MultiPolygon):
        return list(geom.geoms)
    return [g for g in getattr(geom, "geoms", []) if isinstance(g, Polygon)]


def space_color(long_name):
    name = (long_name or "").lower()
    if "aufzug" in name:
        return "#e53935"
    if "treppe" in name or "stiegenhaus" in name:
        return "#1e88e5"
    return "#e0e0e0"


def collect(model, storey_name):
    storey = next(s for s in model.by_type("IfcBuildingStorey") if s.Name == storey_name)
    elements = ue.get_decomposition(storey)
    spaces = [(s, footprint(s)) for s in elements if s.is_a("IfcSpace")]
    walls = [wall_footprint(w) for w in elements if w.is_a("IfcWall")]
    return [(s, g) for s, g in spaces if g is not None], [w for w in walls if w is not None]


def draw(storey_name, spaces, walls, bounds, out):
    fig, ax = plt.subplots(figsize=(12, 12 * (bounds[3] - bounds[1]) / (bounds[2] - bounds[0])))
    for space, geom in spaces:
        color = space_color(space.LongName)
        for poly in polygons(geom):
            ax.fill(*poly.exterior.xy, facecolor=color, edgecolor="#757575",
                    linewidth=0.5, alpha=0.6)
        point = geom.representative_point()
        ax.text(point.x, point.y, space.LongName or "?", ha="center", va="center", fontsize=8)
    for wall in walls:
        for poly in polygons(wall):
            ax.plot(*poly.exterior.xy, color="black", linewidth=0.6)
            for hole in poly.interiors:
                ax.plot(*hole.xy, color="black", linewidth=0.6)
    pad = 1.0
    ax.set_xlim(bounds[0] - pad, bounds[2] + pad)
    ax.set_ylim(bounds[1] - pad, bounds[3] + pad)
    ax.set_aspect("equal")
    ax.set_title(f"{storey_name} – {MODEL.name}")
    ax.set_xlabel("x [m]")
    ax.set_ylabel("y [m]")
    out.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out, dpi=150, bbox_inches="tight")
    plt.close(fig)
    print(f"{storey_name}: {len(spaces)} Räume, {len(walls)} Wände -> {out}")


if __name__ == "__main__":
    jobs = dict(arg.split("=", 1) for arg in sys.argv[1:]) if len(sys.argv) > 1 else DEFAULT_JOBS
    model = ifcopenshell.open(MODEL)
    data = {name: collect(model, name) for name in jobs}
    everything = unary_union([g for sp, wl in data.values() for g in [g for _, g in sp] + wl])
    for name, out in jobs.items():
        draw(name, *data[name], everything.bounds, Path(out))
