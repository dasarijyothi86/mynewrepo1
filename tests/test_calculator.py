import pytest
from src.calculator import add, subtract, multiply, divide

# ── ADD ──────────────────────────────────────────
def test_add_positive_numbers():
    """Add two positive numbers"""
    assert add(2, 3) == 5

def test_add_negative_numbers():
    """Add two negative numbers"""
    assert add(-1, -1) == -2

def test_add_zero():
    """Add zero to a number"""
    assert add(5, 0) == 5

# ── SUBTRACT ─────────────────────────────────────
def test_subtract_positive_numbers():
    """Subtract two positive numbers"""
    assert subtract(10, 4) == 6

def test_subtract_negative_result():
    """Subtract resulting in negative"""
    assert subtract(2, 5) == -3

# ── MULTIPLY ─────────────────────────────────────
def test_multiply_positive_numbers():
    """Multiply two positive numbers"""
    assert multiply(3, 4) == 12

def test_multiply_by_zero():
    """Multiply by zero always returns zero"""
    assert multiply(5, 0) == 0

def test_multiply_negative_numbers():
    """Multiply two negative numbers returns positive"""
    assert multiply(-2, -3) == 6

# ── DIVIDE ───────────────────────────────────────
def test_divide_positive_numbers():
    """Divide two positive numbers"""
    assert divide(10, 2) == 5

def test_divide_resulting_in_float():
    """Divide resulting in float"""
    assert divide(7, 2) == 3.5

def test_divide_by_zero_raises_error():
    """Dividing by zero must raise ValueError"""
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)

def test_divide_negative_numbers():
    """Divide negative by positive"""
    assert divide(-10, 2) == -5