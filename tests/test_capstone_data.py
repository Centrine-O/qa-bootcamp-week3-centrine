# Capstone, area B: data integrity rules for data/shop.db (read-only)
# Expected results come from my own data rules, written in my design notes.
import pytest


def table_count(db, table):
    return db.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]


# Rule 1: an order's total equals the sum of quantity x unit price across its items
@pytest.mark.xfail(strict=True, reason="Known defect: order 57 total is 477.90 but its items add up to 467.90")
def test_every_order_total_matches_its_items(db):
    assert table_count(db, "orders") > 0 and table_count(db, "order_items") > 0, "Tables are empty"
    rows = db.execute("""
        SELECT o.id, o.total, ROUND(SUM(oi.quantity * oi.unit_price), 2) AS items_total
        FROM orders o
        JOIN order_items oi ON oi.order_id = o.id
        GROUP BY o.id, o.total
        HAVING ABS(o.total - SUM(oi.quantity * oi.unit_price)) > 0.01
    """).fetchall()
    assert rows == [], f"{len(rows)} orders have a total that doesn't match their items: {rows}"


# Rule 2: every order item has a quantity above zero and points to an order and a product that exist
ITEM_CHECKS = {
    "quantity above zero": """
        SELECT id, order_id, quantity FROM order_items
        WHERE quantity < 1 OR quantity IS NULL
    """,
    "points to an existing order": """
        SELECT oi.id, oi.order_id FROM order_items oi
        LEFT JOIN orders o ON o.id = oi.order_id
        WHERE o.id IS NULL
    """,
    "points to an existing product": """
        SELECT oi.id, oi.product_id FROM order_items oi
        LEFT JOIN products p ON p.id = oi.product_id
        WHERE p.id IS NULL
    """,
}


@pytest.mark.parametrize("check", [
    pytest.param("quantity above zero", marks=pytest.mark.xfail(
        strict=True, reason="Known defect: items 77, 110, 130 and 135 have quantities 0, -2, -1 and 0")),
    "points to an existing order",
    "points to an existing product",
])
def test_every_order_item_is_valid(db, check):
    assert table_count(db, "order_items") > 0, "order_items is empty"
    rows = db.execute(ITEM_CHECKS[check]).fetchall()
    assert rows == [], f"{len(rows)} order items break '{check}': {rows}"
