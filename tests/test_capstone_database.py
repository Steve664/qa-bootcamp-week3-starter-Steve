import pytest

@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: orders 1, 24 and 48 reference missing customers."
)
def test_capstone_orders_reference_existing_customers(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT o.id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL
    """)

    invalid_orders = cursor.fetchall()

    assert invalid_orders == [], (
        f"Orders reference missing customers: {invalid_orders}"
    )


@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: four order items have zero or negative quantities."
)
def test_capstone_order_items_have_valid_quantities(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT id, quantity
        FROM order_items
        WHERE quantity < 1
    """)

    invalid_items = cursor.fetchall()

    assert invalid_items == [], (
        f"Order items have invalid quantities: {invalid_items}"
    )


def test_capstone_products_have_non_negative_stock(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT id, stock
        FROM products
        WHERE stock < 0
    """)

    invalid_products = cursor.fetchall()

    assert invalid_products == [], (
        f"Products have negative stock: {invalid_products}"
    )

@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: orders 11 and 36 have no order items."
)
def test_capstone_every_order_has_at_least_one_item(db):
    cursor = db.cursor()

    cursor.execute("""
        SELECT o.id
        FROM orders o
        LEFT JOIN order_items oi ON o.id = oi.order_id
        WHERE oi.order_id IS NULL
    """)

    empty_orders = cursor.fetchall()

    assert empty_orders == [], (
        f"Orders without items found: {empty_orders}"
    )
