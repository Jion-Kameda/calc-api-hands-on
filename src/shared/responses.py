import json

import azure.functions as func


def success_response(operation: str, a: float, b: float, result: float) -> func.HttpResponse:
    body = {
        "operation": operation,
        "a": a,
        "b": b,
        "result": result,
    }
    return func.HttpResponse(
        body=json.dumps(body),
        status_code=200,
        mimetype="application/json",
    )


def error_response(error_code: str, message: str, status_code: int = 400) -> func.HttpResponse:
    body = {
        "errorCode": error_code,
        "message": message,
    }
    return func.HttpResponse(
        body=json.dumps(body),
        status_code=status_code,
        mimetype="application/json",
    )
