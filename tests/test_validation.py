import pytest

from shared.error_codes import DIVISION_BY_ZERO, INVALID_PARAMETER, MISSING_PARAMETER, NEGATIVE_VALUE_NOT_ALLOWED
from shared.validation import ValidationError, parse_and_validate_operands, validate_divisor


def test_parse_and_validate_operands_success() -> None:
    a_value, b_value = parse_and_validate_operands({"A": "3", "B": "2.5"})
    assert a_value == 3.0
    assert b_value == 2.5


def test_parse_and_validate_operands_missing_parameter() -> None:
    with pytest.raises(ValidationError) as error:
        parse_and_validate_operands({"A": "3"})

    assert error.value.error_code == MISSING_PARAMETER


def test_parse_and_validate_operands_invalid_parameter() -> None:
    with pytest.raises(ValidationError) as error:
        parse_and_validate_operands({"A": "abc", "B": "2"})

    assert error.value.error_code == INVALID_PARAMETER


def test_parse_and_validate_operands_negative_value() -> None:
    with pytest.raises(ValidationError) as error:
        parse_and_validate_operands({"A": "-1", "B": "2"})

    assert error.value.error_code == NEGATIVE_VALUE_NOT_ALLOWED


def test_validate_divisor_zero() -> None:
    with pytest.raises(ValidationError) as error:
        validate_divisor(0.0)

    assert error.value.error_code == DIVISION_BY_ZERO
