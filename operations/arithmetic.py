"""Arithmetic operations for the calculator."""


def addition(a, b):
    """Return the sum of two numbers."""
    return a + b


def subtraction(a, b):
    """Return the difference between two numbers."""
    return a - b


def multiplication(a, b):
    """Return the product of two numbers."""
    return a * b


def division(a, b):
    """Return the quotient of two numbers."""
    if b == 0:
        return "Cannot divide by zero"
    return a / b
