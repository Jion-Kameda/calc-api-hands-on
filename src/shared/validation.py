from collections.abc import Mapping

from shared.error_codes import DIVISION_BY_ZERO, INVALID_PARAMETER, MISSING_PARAMETER, NEGATIVE_VALUE_NOT_ALLOWED


class ValidationError(ValueError):
    def __init__(self, error_code: str, message: str) -> None:
        super().__init__(message)
        self.error_code = error_code
        self.message = message


def parse_and_validate_operands(params: Mapping[str, str]) -> tuple[float, float]:
    a_raw = params.get("A")
    b_raw = params.get("B")

    if a_raw is None or b_raw is None:
        raise ValidationError(MISSING_PARAMETER, "Query parameters A and B are required.")

    try:
        a_value = float(a_raw)
        b_value = float(b_raw)
    except (TypeError, ValueError) as exc:
        raise ValidationError(INVALID_PARAMETER, "A and B must be numeric values.") from exc

    if a_value < 0 or b_value < 0:
        raise ValidationError(
            NEGATIVE_VALUE_NOT_ALLOWED,
            "A and B must be non-negative numeric values.",
        )

    return a_value, b_value


def validate_divisor(b_value: float) -> None:
    if b_value == 0:
        raise ValidationError(DIVISION_BY_ZERO, "B must not be zero for divide operation.")
