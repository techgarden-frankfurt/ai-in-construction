"""Find and open the downloaded IFC models."""

from pathlib import Path

import ifcopenshell

REPO_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = REPO_ROOT / "models"
RESULTS_DIR = REPO_ROOT / "results"


def find_models() -> list[Path]:
    """Return all .ifc files in models/, sorted by name."""
    return sorted(MODELS_DIR.glob("*.ifc"))


def resolve_model_path(name_or_path: str | Path) -> Path:
    """Accept a path ('models/x.ifc') or a short name ('x' / 'x.ifc' inside models/)."""
    path = Path(name_or_path)
    if path.is_file():
        return path
    for candidate in (MODELS_DIR / path.name, MODELS_DIR / f"{path.name}.ifc"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError(
        f"Model not found: {name_or_path}. Run 'python models/download_models.py' first."
    )


def load_model(name_or_path: str | Path) -> ifcopenshell.file:
    """Open an IFC model (read-only use; the file on disk is never changed)."""
    return ifcopenshell.open(str(resolve_model_path(name_or_path)))
