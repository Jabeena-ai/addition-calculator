from src.multiplication import multiply_numbers


def test_multiply_positive_numbers():
    assert multiply_numbers(10, 20) == 200


def test_multiply_negative_numbers():
    assert multiply_numbers(-10, -20) == 200


def test_multiply_zero():
    assert multiply_numbers(10, 0) == 0


def test_multiply_decimal_numbers():
    assert multiply_numbers(2.5, 3.5) == 8.75