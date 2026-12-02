import pytest
import requests

API_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Setup: create a cart and give the test its id
    response = requests.post(f"{API_URL}/carts", timeout=10)
    assert response.status_code == 201
    cart_id = response.json()["id"]

    yield cart_id

    # Cleanup: runs after the test, even if it failed
    requests.delete(f"{API_URL}/carts/{cart_id}", timeout=10)
