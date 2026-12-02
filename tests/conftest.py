import sqlite3
from pathlib import Path
import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

HEADERS = {
    "Content-Type": "application/json",
    "Accept": "application/json"
}

@pytest.fixture
def cart():
    response = requests.post(
        f"{BASE_URL}/carts",
        headers=HEADERS,
        timeout=10
    )

    print("Cart creation status:", response.status_code)
    print("Cart creation response:", response.text)

    assert response.status_code == 201

    cart_id = response.json()["id"]

    yield cart_id

    requests.delete(
        f"{BASE_URL}/carts/{cart_id}",
        headers=HEADERS,
        timeout=10
    )


@pytest.fixture
def db():

    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"

    # Open the database in read-only mode
    connection = sqlite3.connect(
        f"{db_path.as_uri()}?mode=ro",
        uri=True
    )

    yield connection

    connection.close()