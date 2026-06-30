import json
from dataclasses import dataclass

import azure.functions as func

from function_app import divide_endpoint, multiply_endpoint


@dataclass
class DummyContext:
    invocation_id: str = "test-invocation-id"


def _create_get_request(params: dict[str, str]) -> func.HttpRequest:
    return func.HttpRequest(
        method="GET",
        url="http://localhost/api/test",
        params=params,
        body=b"",
    )


def test_multiply_endpoint_success() -> None:
    response = multiply_endpoint(_create_get_request({"A": "3", "B": "2"}), DummyContext())
    payload = json.loads(response.get_body())

    assert response.status_code == 200
    assert payload["operation"] == "multiply"
    assert payload["result"] == 6.0


def test_divide_endpoint_success() -> None:
    response = divide_endpoint(_create_get_request({"A": "10", "B": "4"}), DummyContext())
    payload = json.loads(response.get_body())

    assert response.status_code == 200
    assert payload["operation"] == "divide"
    assert payload["result"] == 2.5


def test_multiply_endpoint_missing_parameter() -> None:
    response = multiply_endpoint(_create_get_request({"A": "3"}), DummyContext())
    payload = json.loads(response.get_body())

    assert response.status_code == 400
    assert payload["errorCode"] == "MISSING_PARAMETER"


def test_divide_endpoint_division_by_zero() -> None:
    response = divide_endpoint(_create_get_request({"A": "10", "B": "0"}), DummyContext())
    payload = json.loads(response.get_body())

    assert response.status_code == 400
    assert payload["errorCode"] == "DIVISION_BY_ZERO"
