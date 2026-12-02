# Each test runs the query from sql/data-quality.sql for one rule.
# The query returns the rows that break the rule, so no rows means the rule holds.


def test_every_order_has_a_customer(db):
    rows = db.execute("""
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON c.id = o.customer_id
        WHERE c.id IS NULL
    """).fetchall()
    assert rows == [], f"{len(rows)} orders point to a customer that doesn't exist: {rows}"


def test_no_two_customers_share_an_email(db):
    rows = db.execute("""
        SELECT email, COUNT(*) AS customers_with_email
        FROM customers
        GROUP BY email
        HAVING COUNT(*) > 1
    """).fetchall()
    assert rows == [], f"{len(rows)} emails are shared by more than one customer: {rows}"


# Optional: rules 3 to 5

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


def test_every_order_has_at_least_one_item(db):
    rows = db.execute("""
        SELECT o.id, o.status
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        WHERE oi.id IS NULL
    """).fetchall()
    assert rows == [], f"{len(rows)} orders have no items: {rows}"
