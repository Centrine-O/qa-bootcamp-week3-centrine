# Capstone, area A: Toolshop API cart quantities
# Expected results come from the API docs for POST /carts/{id} and PUT /carts/{cartId}/product/quantity.
import pytest
import requests

from conftest import API_URL


def first_product_id():
    response = requests.get(f"{API_URL}/products", timeout=10)
    assert response.status_code == 200
    return response.json()["data"][0]["id"]


def cart_items(cart_id):
    response = requests.get(f"{API_URL}/carts/{cart_id}", timeout=10)
    assert response.status_code == 200
    return response.json()["cart_items"]


def add_one(cart_id, product_id):
    response = requests.post(f"{API_URL}/carts/{cart_id}",
                             json={"product_id": product_id, "quantity": 1}, timeout=10)
    assert response.status_code == 200


# Risk 1: a zero or negative quantity is accepted and corrupts the cart
@pytest.mark.xfail(strict=True, reason="Known defect: API returns 404 instead of the documented 422 for an invalid quantity")
@pytest.mark.parametrize("quantity", [0, -1], ids=["zero", "negative"])
def test_invalid_quantity_is_rejected_with_422(cart, quantity):
    print(f"Cart id: {cart}")
    response = requests.post(f"{API_URL}/carts/{cart}",
                             json={"product_id": first_product_id(), "quantity": quantity}, timeout=10)

    # Docs: 422 when the content can't be processed. Checking the exact code, not just "not 200".
    assert response.status_code == 422, f"Expected 422, got {response.status_code}: {response.text}"
    assert cart_items(cart) == []


# Risk 2: updating a quantity doesn't change what's stored, or adds a second line instead
def test_updating_a_quantity_changes_the_stored_quantity(cart):
    print(f"Cart id: {cart}")
    product_id = first_product_id()
    add_one(cart, product_id)

    update = requests.put(f"{API_URL}/carts/{cart}/product/quantity",
                          json={"product_id": product_id, "quantity": 3}, timeout=10)
    assert update.status_code == 200, f"Expected 200, got {update.status_code}: {update.text}"

    items = [item for item in cart_items(cart) if item["product_id"] == product_id]
    assert len(items) == 1, f"Expected one line for the product, got {len(items)}"
    assert items[0]["quantity"] == 3


@pytest.mark.xfail(strict=True, reason='Known defect: update returns {"result": "item added or updated"}, docs say {"success": true}')
def test_update_response_matches_the_docs(cart):
    print(f"Cart id: {cart}")
    product_id = first_product_id()
    add_one(cart, product_id)

    update = requests.put(f"{API_URL}/carts/{cart}/product/quantity",
                          json={"product_id": product_id, "quantity": 3}, timeout=10)
    assert update.json() == {"success": True}
