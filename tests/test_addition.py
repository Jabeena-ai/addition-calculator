
from src.addition import add_numbers


def test_add_positive_numbers():
    assert add_numbers(10, 20) == 30


def test_add_negative_numbers():
    assert add_numbers(-10, -20) == -30


def test_add_zero():
    assert add_numbers(10, 0) == 10


def test_add_decimal_numbers():
    assert add_numbers(2.5, 3.5) == 6.0
