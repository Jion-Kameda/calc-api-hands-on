import logging

import azure.functions as func

from shared.error_codes import DIVISION_BY_ZERO
from shared.operations import divide_values, multiply_values
from shared.responses import error_response, success_response
from shared.validation import ValidationError, parse_and_validate_operands, validate_divisor

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)


def _get_client_ip(req: func.HttpRequest) -> str:
    forwarded_for = req.headers.get("x-forwarded-for", "")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()
    return "unknown"


def _get_request_id(context: func.Context | None) -> str:
    if context and context.invocation_id:
        return context.invocation_id
    return "unknown"


def _log(level: int, req: func.HttpRequest, context: func.Context | None, message: str) -> None:
    ip = _get_client_ip(req)
    request_id = _get_request_id(context)
    logging.log(level, "[%s] - [%s] - %s", ip, request_id, message)


def _handle_success(
    req: func.HttpRequest,
    context: func.Context | None,
    operation_name: str,
    a: float,
    b: float,
    result: float,
) -> func.HttpResponse:
    _log(logging.INFO, req, context, f"{operation_name} OK")
    return success_response(operation_name, a, b, result)


def _handle_validation_error(
    req: func.HttpRequest,
    context: func.Context | None,
    error: ValidationError,
) -> func.HttpResponse:
    _log(logging.WARNING, req, context, f"Validation error: {error.error_code} - {error.message}")
    return error_response(error.error_code, error.message)


def _handle_unexpected_error(req: func.HttpRequest, context: func.Context | None) -> func.HttpResponse:
    _log(logging.ERROR, req, context, "Unexpected error")
    return error_response("INTERNAL_SERVER_ERROR", "An unexpected error occurred.", status_code=500)


@app.route(route="multiply", methods=["GET"])
def multiply_endpoint(req: func.HttpRequest, context: func.Context) -> func.HttpResponse:
    try:
        a, b = parse_and_validate_operands(req.params)
        result = multiply_values(a, b)
        return _handle_success(req, context, "multiply", a, b, result)
    except ValidationError as error:
        return _handle_validation_error(req, context, error)
    except Exception:
        return _handle_unexpected_error(req, context)


@app.route(route="divide", methods=["GET"])
def divide_endpoint(req: func.HttpRequest, context: func.Context) -> func.HttpResponse:
    try:
        a, b = parse_and_validate_operands(req.params)
        validate_divisor(b)
        result = divide_values(a, b)
        return _handle_success(req, context, "divide", a, b, result)
    except ValidationError as error:
        return _handle_validation_error(req, context, error)
    except ZeroDivisionError:
        # Safety net in case divide_values is reused without prior validation.
        return _handle_validation_error(
            req,
            context,
            ValidationError(DIVISION_BY_ZERO, "B must not be zero for divide operation."),
        )
    except Exception:
        return _handle_unexpected_error(req, context)
