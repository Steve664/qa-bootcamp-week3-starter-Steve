import pytest


@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: 3 orders belong to customers that do not exist.",
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL;
    """

    cursor = db.execute(query)
    rows = cursor.fetchall()

    assert rows == [], (
        f"{len(rows)} orders belong to customers that do not exist"
    )


@pytest.mark.xfail(
    strict=True,
    reason="Known database defect: 2 duplicate email groups were found.",
)
def test_no_customers_share_an_email(db):
    query = """
        SELECT email, COUNT(*) AS duplicate
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1;
    """

    cursor = db.execute(query)
    rows = cursor.fetchall()

    assert rows == [], (
        f"{len(rows)} duplicate email groups were found"
    )