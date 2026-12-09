"""Parametrized and JSON data-driven API tests for Toolshop.

Combines inline endpoint parametrization for unauthorized user routes with
external test cases loaded from tests/data/api_cases.json.
"""
import json
from pathlib import Path
import pytest


@pytest.mark.api
@pytest.mark.parametrize(
    "endpoint",
    [
        "/users/me",
        "/users/999999",
    ],
)
def test_parametrize_01_unauthorized_requests(api, endpoint):
    """Protected user endpoints reject unauthenticated GET requests with HTTP 401."""
    response = api.get(endpoint)

    assert response.status == 401, (
        f"{endpoint}: expected 401, got "
        f"{response.status}. Body: {response.text()}"
    )


DATA_FILE = Path(__file__).resolve().parents[1] / "data" / "api_cases.json"

with DATA_FILE.open(encoding="utf-8") as file:
    API_CASES = json.load(file)


@pytest.mark.api
@pytest.mark.parametrize(
    "case",
    API_CASES,
    ids=[case["name"] for case in API_CASES],
)
def test_parametrize_02_api_cases_from_json(api, case):
    """GET endpoints defined in api_cases.json return their expected HTTP status."""
    response = api.get(case["endpoint"])

    assert response.status == case["expected_status"], (
        f"{case['name']}: expected {case['expected_status']}, "
        f"got {response.status}. Body: {response.text()}"
    )
