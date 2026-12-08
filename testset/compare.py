"""Compare the results of Weg 1 and Weg 3 against the expected values set by a person.

Usage:
    python testset/compare.py

Reads testset/expected/*.csv and testset/results/<weg>/*.csv and prints one Markdown table.
Only the Python standard library is used, so it runs without ifcopenshell.
"""

import csv
import sys
from pathlib import Path

TESTSET_DIR = Path(__file__).resolve().parent
EXPECTED_DIR = TESTSET_DIR / "expected"
RESULTS_DIR = TESTSET_DIR / "results"
WEGE = ("weg1", "weg3")
DEFAULT_TOLERANCE_M2 = 0.1


def read_csv(path: Path) -> list[dict] | None:
    """Return the rows of a CSV file, or None if the file does not exist."""
    if not path.is_file():
        return None
    with path.open(newline="", encoding="utf-8") as f:
        return [
            {k.strip(): (v or "").strip() for k, v in row.items() if k}
            for row in csv.DictReader(f)
        ]


def to_float(text: str) -> float | None:
    """Parse '12.5', '12,5' or '12,5 m²'; return None if it is not a number."""
    cleaned = text.replace("m²", "").replace("m2", "").replace(",", ".").strip()
    try:
        return float(cleaned)
    except ValueError:
        return None


def compare_r1(expected: list[dict], result: list[dict]) -> dict:
    """Data quality: per expected wall, is the reported status (ok/missing) the same?"""
    reported = {row["guid"]: row.get("status", "").lower() for row in result if row.get("guid")}
    counts = {"richtig": 0, "falsch": 0, "nicht beantwortet": 0}
    for row in expected:
        status = reported.get(row["guid"])
        if status is None:
            counts["nicht beantwortet"] += 1
        elif status == row["expected"].lower():
            counts["richtig"] += 1
        else:
            counts["falsch"] += 1
    return counts


def _pair(a: str, b: str) -> frozenset:
    return frozenset((a, b))


def compare_r2(expected: list[dict], result: list[dict]) -> dict:
    """Duplicates: reported pairs against pairs the expert confirmed or rejected."""
    confirmed = {
        _pair(r["guid_1"], r["guid_2"]) for r in expected if r["expected"].lower() == "duplicate"
    }
    rejected = {
        _pair(r["guid_1"], r["guid_2"])
        for r in expected
        if r["expected"].lower() == "not_duplicate"
    }
    reported = {
        _pair(r["guid_1"], r["guid_2"]) for r in result if r.get("guid_1") and r.get("guid_2")
    }
    return {
        "richtig": len(reported & confirmed),
        "falsch gemeldet": len(reported & rejected),
        "ungeprüft": len(reported - confirmed - rejected),
        "übersehen": len(confirmed - reported),
    }


def compare_r3(expected: list[dict], result: list[dict]) -> dict:
    """Areas: per expected room, is the reported area within the tolerance?"""
    reported = {row["guid"]: to_float(row.get("area_m2", "")) for row in result if row.get("guid")}
    counts = {"richtig": 0, "falsch": 0, "nicht beantwortet": 0}
    for row in expected:
        target = to_float(row["expected_area_m2"])
        tolerance = to_float(row.get("tolerance_m2", "")) or DEFAULT_TOLERANCE_M2
        value = reported.get(row["guid"])
        if value is None:
            counts["nicht beantwortet"] += 1
        elif target is not None and abs(value - target) <= tolerance:
            counts["richtig"] += 1
        else:
            counts["falsch"] += 1
    return counts


CHECKS = [
    ("R1 Datenqualität", "r1_data_quality.csv", compare_r1),
    ("R2 Doppelte Bauteile", "r2_duplicates.csv", compare_r2),
    ("R3 Raumflächen", "r3_areas.csv", compare_r3),
]


def format_counts(counts: dict) -> str:
    return ", ".join(f"{key}: {value}" for key, value in counts.items())


def main() -> int:
    lines = ["| Anforderung | Weg | Ergebnis |", "|---|---|---|"]
    for title, filename, check in CHECKS:
        expected = read_csv(EXPECTED_DIR / filename)
        if not expected:
            lines.append(f"| {title} | – | keine Erwartung eingetragen |")
            continue
        for weg in WEGE:
            result = read_csv(RESULTS_DIR / weg / filename)
            if result is None:
                lines.append(f"| {title} | {weg} | kein Ergebnis |")
            else:
                lines.append(f"| {title} | {weg} | {format_counts(check(expected, result))} |")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
