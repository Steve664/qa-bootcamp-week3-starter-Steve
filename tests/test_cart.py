
import requests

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


def test_adding_a_product_to_the_cart_works(cart):
    print(f"Cart ID: {cart}")

    product_id = get_first_product_id()

    # Add a product to the cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id,
            "quantity": 10
        },
        timeout=10
    )

    assert response.status_code == 200
    assert response.json() == {
        "result": "item added or updated"
    }

    # Retrieve the cart
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10
    )

    assert cart_response.status_code == 200

    items = cart_response.json()["cart_items"]

    # Verify the product and quantity
    assert len(items) == 1
    assert items[0]["product_id"] == product_id
    assert items[0]["quantity"] == 10


def test_missing_quantity_is_rejected(cart):
    print(f"Cart ID: {cart}")

    product_id = get_first_product_id()

    # Send a request without quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id
        },
        timeout=10
    )

    # Verify validation error
    assert response.status_code == 422
    assert "quantity" in response.json()["message"].lower()
