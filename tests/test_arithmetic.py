"""Tests for calculator arithmetic operations."""

import pytest
from operations.arithmetic import addition, subtraction, multiplication, division

# Testing addition functionality
def test_addition_positive_numbers():
    assert addition(5, 3) == 8

def test_addition_negative_numbers():
    assert addition(-5, -3) == -8

def test_addition_mixed_numbers():
    assert addition(-5, 3) == -2

def test_addition_with_zero():
    assert addition(0, 5) == 5

def test_addition_floating_numbers():
    assert addition(2.5, 3.5) == 6.0


# Testing subtraction functionality
def test_subtraction_positive_numbers():
    assert subtraction(10, 5) == 5

def test_subtraction_negative_result():
    assert subtraction(5, 10) == -5

def test_subtraction_negative_numbers():
    assert subtraction(-5, -3) == -2

#Testing multiplication functionality
def test_multiplication_positive_numbers():
    assert multiplication(5, 3) == 15

def test_multiplication_negative_numbers():
    assert multiplication(-5, 3) == -15

def test_multiplication_floating_numbers():
    assert multiplication(2.5, 4) == 10.0

#Testing division functionality
def test_division_exact_result():
    assert division(10, 2) == 5

def test_division_floating_result():
    assert division(10, 3) == pytest.approx(3.3333333333)

def test_division_by_zero():
    assert division(5, 0) == "Cannot divide by zero"
