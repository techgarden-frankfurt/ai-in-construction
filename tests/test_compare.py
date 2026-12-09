"""Tests for testset/compare.py (standard library only, no IFC model needed)."""

import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "compare", Path(__file__).resolve().parent.parent / "testset" / "compare.py"
)
compare = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(compare)


def test_r1_counts_only_expected_walls():
    expected = [
        {"guid": "A", "expected": "missing"},
        {"guid": "B", "expected": "ok"},
        {"guid": "C", "expected": "ok"},
    ]
    result = [
        {"guid": "A", "status": "missing"},
        {"guid": "B", "status": "missing"},
        {"guid": "Z", "status": "missing"},  # not in the sample, ignored
    ]
    assert compare.compare_r1(expected, result) == {
        "richtig": 1,
        "falsch": 1,
        "nicht beantwortet": 1,
    }


def test_r2_pairs_are_order_independent():
    expected = [
        {"guid_1": "A", "guid_2": "B", "expected": "duplicate"},
        {"guid_1": "C", "guid_2": "D", "expected": "not_duplicate"},
        {"guid_1": "E", "guid_2": "F", "expected": "duplicate"},
    ]
    result = [
        {"guid_1": "B", "guid_2": "A"},
        {"guid_1": "C", "guid_2": "D"},
        {"guid_1": "X", "guid_2": "Y"},
    ]
    assert compare.compare_r2(expected, result) == {
        "richtig": 1,
        "falsch gemeldet": 1,
        "ungeprüft": 1,
        "übersehen": 1,
    }


def test_r3_tolerance_and_decimal_comma():
    expected = [
        {"guid": "R1", "expected_area_m2": "12,50", "tolerance_m2": ""},
        {"guid": "R2", "expected_area_m2": "20", "tolerance_m2": "0.5"},
        {"guid": "R3", "expected_area_m2": "8", "tolerance_m2": ""},
    ]
    result = [
        {"guid": "R1", "area_m2": "12.55 m²"},
        {"guid": "R2", "area_m2": "21"},
    ]
    assert compare.compare_r3(expected, result) == {
        "richtig": 1,
        "falsch": 1,
        "nicht beantwortet": 1,
    }


def test_read_csv_missing_file_returns_none(tmp_path):
    assert compare.read_csv(tmp_path / "nope.csv") is None
