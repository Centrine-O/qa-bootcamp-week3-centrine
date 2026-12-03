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


import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "shop.db"


@pytest.fixture
def db():
    # Setup: open shop.db read-only, so no test can change the data
    connection = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)

    yield connection

    # Cleanup: always close the connection, even if the test failed
    connection.close()
