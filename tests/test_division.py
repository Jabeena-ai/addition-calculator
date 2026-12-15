import pytest
from src.division import divide_numbers


def test_divide_positive_numbers():
    assert divide_numbers(20, 10) == 2


def test_divide_negative_numbers():
    assert divide_numbers(-20, -10) == 2


def test_divide_zero_numerator():
    assert divide_numbers(0, 10) == 0


def test_divide_decimal_numbers():
    assert divide_numbers(5.5, 2.0) == 2.75


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
        divide_numbers(10, 0)