from src.subtraction import subtract_numbers


def test_subtract_positive_numbers():
    assert subtract_numbers(20, 10) == 10


def test_subtract_negative_numbers():
    assert subtract_numbers(-10, -20) == 10


def test_subtract_zero():
    assert subtract_numbers(10, 0) == 10


def test_subtract_decimal_numbers():
    assert subtract_numbers(5.5, 2.5) == 3.0