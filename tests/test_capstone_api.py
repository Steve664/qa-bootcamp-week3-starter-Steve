
import requests
import pytest

BASE_URL = "https://api.practicesoftwaretesting.com"

HEADERS = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}


def get_first_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        headers=HEADERS,
        timeout=10
    )

    assert response.status_code == 200

    return response.json()["data"][0]["id"]


def test_capstone_add_product_to_cart(cart):
    product_id = get_first_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id,
            "quantity": 2
        },
        timeout=10
    )

    assert response.status_code == 200
    assert response.json()["result"] == "item added or updated"

    # Verify the actual cart contents
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10
    )

    assert cart_response.status_code == 200

    items = cart_response.json()["cart_items"]

    assert len(items) == 1
    assert items[0]["product_id"] == product_id
    assert items[0]["quantity"] == 2


def test_capstone_missing_quantity_is_rejected(cart):
    product_id = get_first_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id
        },
        timeout=10
    )

    assert response.status_code == 422
    assert "quantity" in response.json()["message"].lower()


@pytest.mark.parametrize("quantity", [0, -1, 100])
def test_capstone_invalid_quantity_is_rejected(cart, quantity):
    product_id = get_first_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id,
            "quantity": quantity
        },
        timeout=10
    )

    assert response.status_code == 422
