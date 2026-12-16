"""Tests for the calculator power operation."""

from operations.power import power


def test_power_positive_exponent():
    """Verify power calculation with a positive exponent."""
    assert power(2, 3) == 8


def test_power_zero_exponent():
    """Verify that a number raised to zero equals one."""
    assert power(5, 0) == 1


def test_power_negative_exponent():
    """Verify power calculation with a negative exponent."""
    assert power(2, -2) == 0.25
