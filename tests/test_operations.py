from shared.operations import divide_values, multiply_values


def test_multiply_values_with_decimal() -> None:
    assert multiply_values(3.5, 2.0) == 7.0


def test_divide_values_with_decimal_result() -> None:
    assert divide_values(10.0, 4.0) == 2.5
