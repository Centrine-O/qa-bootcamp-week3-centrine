import pytest
import requests

from conftest import API_URL


def first_product_id():
    response = requests.get(f"{API_URL}/products", timeout=10)
    assert response.status_code == 200
    return response.json()["data"][0]["id"]


def test_adding_a_product_works(cart):
    print(f"Cart id: {cart}")
    product_id = first_product_id()

    response = requests.post(f"{API_URL}/carts/{cart}",
                             json={"product_id": product_id, "quantity": 2}, timeout=10)
    assert response.status_code == 200

    cart_response = requests.get(f"{API_URL}/carts/{cart}", timeout=10)
    assert cart_response.status_code == 200
    items = cart_response.json()["cart_items"]
    added = [item for item in items if item["product_id"] == product_id]
    assert len(added) == 1
    assert added[0]["quantity"] == 2


@pytest.mark.xfail(strict=True, reason="Known defect: POST /carts/{id} without quantity returns 404 instead of 422. Found on Day 13; the same request with quantity returns 200")
def test_missing_quantity_is_rejected(cart):
    print(f"Cart id: {cart}")
    product_id = first_product_id()

    response = requests.post(f"{API_URL}/carts/{cart}",
                             json={"product_id": product_id}, timeout=10)
    assert response.status_code == 422
    assert "quantity" in response.text.lower()
