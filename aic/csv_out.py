"""Write result rows as CSV into results/."""

import csv
from pathlib import Path

from aic.model_io import RESULTS_DIR


def save_csv(rows: list[dict], filename: str) -> Path:
    """Write a list of dicts to results/<filename> and return the path.

    Columns come from the keys of all rows, in first-seen order.
    An empty list still produces a file (header only, if known).
    """
    RESULTS_DIR.mkdir(exist_ok=True)
    path = RESULTS_DIR / filename
    columns: list[str] = []
    for row in rows:
        for key in row:
            if key not in columns:
                columns.append(key)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=columns or ["info"])
        writer.writeheader()
        writer.writerows(rows)
    return path
