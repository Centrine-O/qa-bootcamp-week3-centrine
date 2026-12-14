import pytest

# Each test runs the query from sql/data-quality.sql for one rule.
# The query returns the rows that break the rule, so no rows means the rule holds.


@pytest.mark.xfail(strict=True, reason="Known defect in shop.db: orders 1, 24 and 48 point to customer ids 9001 to 9003, which don't exist. Found with my Day 12 SQL check")
def test_every_order_has_a_customer(db):
    rows = db.execute("""
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL
    """).fetchall()
    assert rows == [], f"{len(rows)} orders point to a customer that doesn't exist: {rows}"


@pytest.mark.xfail(strict=True, reason="Known defect in shop.db: 2 emails are each used by 2 customers. Found with my Day 12 SQL check")
def test_no_two_customers_share_an_email(db):
    rows = db.execute("""
        SELECT email, COUNT(*) AS customers_with_email
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
    """).fetchall()
    assert rows == [], f"{len(rows)} emails are shared by more than one customer: {rows}"


# Optional: rules 3 to 5

@pytest.mark.xfail(strict=True, reason="Known defect in shop.db: items 77, 110, 130 and 135 have quantities 0, -2, -1 and 0. Found with my Day 12 SQL check")
def test_every_order_item_has_a_quantity_of_at_least_1(db):
    rows = db.execute("""
        SELECT id, order_id, quantity
        FROM order_items
        WHERE quantity < 1 OR quantity IS NULL
    """).fetchall()
    assert rows == [], f"{len(rows)} order items have a quantity below 1: {rows}"


def test_no_product_has_negative_stock(db):
    rows = db.execute("""
        SELECT id, name, stock
        FROM products
        WHERE stock < 0
    """).fetchall()
    assert rows == [], f"{len(rows)} products have negative stock: {rows}"


@pytest.mark.xfail(strict=True, reason="Known defect in shop.db: orders 11 (shipped) and 36 (pending) have no items. Found with my Day 12 SQL check")
def test_every_order_has_at_least_one_item(db):
    rows = db.execute("""
        SELECT o.id, o.status
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.id IS NULL
    """).fetchall()
    assert rows == [], f"{len(rows)} orders have no items: {rows}"
