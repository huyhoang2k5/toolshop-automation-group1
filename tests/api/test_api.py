"""Core REST API tests for Toolshop using Playwright APIRequestContext.

Covers health status, product catalog schema, Bearer-token authentication on
protected user endpoints, and cart creation via session fixtures in conftest.py.
"""
import pytest


@pytest.mark.api
def test_api_01_status_returns_toolshop(api):
    """GET /status returns HTTP 200 and identifies the Toolshop application."""
    response = api.get("/status")

    assert response.status == 200, response.text()

    data = response.json()

    assert isinstance(data, dict)
    assert data["app_name"] == "Toolshop"


@pytest.mark.api
def test_api_02_products_returns_valid_json(api):
    """GET /products returns HTTP 200 and a non-empty paginated product list."""
    response = api.get("/products")

    assert response.status == 200, response.text()

    data = response.json()

    assert isinstance(data, dict)
    assert "data" in data
    assert isinstance(data["data"], list)
    assert len(data["data"]) > 0

    product = data["data"][0]

    assert "id" in product
    assert "name" in product
    assert "price" in product


@pytest.mark.api
def test_api_03_users_me_without_token_returns_401(api):
    """GET /users/me without a Bearer token is rejected with HTTP 401."""
    response = api.get("/users/me")

    assert response.status == 401, response.text()


@pytest.mark.api
def test_api_04_users_me_with_token_returns_profile(
    api, auth_headers, test_user
):
    """GET /users/me with a valid Bearer token returns the registered user profile."""
    response = api.get(
        "/users/me",
        headers=auth_headers
    )

    assert response.status == 200, response.text()

    data = response.json()

    assert isinstance(data, dict)
    assert data["email"] == test_user["email"]


@pytest.mark.api
def test_api_05_create_cart_returns_201(api):
    """POST /carts returns HTTP 201 with a non-empty cart ID (returns 404 on BUGGY)."""
    response = api.post("/carts")

    assert response.status == 201, response.text()

    data = response.json()

    assert isinstance(data, dict)
    assert "id" in data
    assert isinstance(data["id"], str)
    assert data["id"]
