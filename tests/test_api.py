import requests

API_URL = "https://api.practicesoftwaretesting.com"


def test_get_products_returns_200_and_a_total():
    response = requests.get(f"{API_URL}/products", timeout=10)

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body["total"], int)
    assert body["total"] > 0


def test_first_product_has_a_name_and_a_price():
    response = requests.get(f"{API_URL}/products", timeout=10)

    assert response.status_code == 200
    first = response.json()["data"][0]
    assert isinstance(first["name"], str) and first["name"] != ""
    assert isinstance(first["price"], (int, float))
    assert first["price"] > 0
