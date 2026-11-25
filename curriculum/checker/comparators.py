from math import isfinite
from typing import Any


def _same_json_type(left: Any, right: Any) -> bool:
    if isinstance(left, bool) or isinstance(right, bool):
        return type(left) is type(right)
    if isinstance(left, (int, float)) and isinstance(right, (int, float)):
        return True
    return type(left) is type(right)


def matches(expected: Any, actual: Any, *, absolute_tolerance: float | None = None) -> bool:
    """Compare JSON-like values without bool/int coercion or guessed normalization."""
    if not _same_json_type(expected, actual):
        return False
    if isinstance(expected, (int, float)) and not isinstance(expected, bool):
        if absolute_tolerance is not None:
            try:
                expected_number, actual_number = float(expected), float(actual)
                return (isfinite(expected_number) and isfinite(actual_number)
                        and abs(expected_number - actual_number) <= absolute_tolerance)
            except (OverflowError, ValueError):
                return False
        return expected == actual
    if isinstance(expected, dict):
        return expected.keys() == actual.keys() and all(
            matches(expected[key], actual[key], absolute_tolerance=absolute_tolerance)
            for key in expected
        )
    if isinstance(expected, list):
        return len(expected) == len(actual) and all(
            matches(want, got, absolute_tolerance=absolute_tolerance)
            for want, got in zip(expected, actual)
        )
    return expected == actual
