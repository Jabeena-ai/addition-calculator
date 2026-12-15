def divide_numbers(a: float, b: float) -> float:
    """Divide the first number by the second."""
    if b == 0:
        raise ZeroDivisionError("Cannot divide by zero.")
    return a / b
