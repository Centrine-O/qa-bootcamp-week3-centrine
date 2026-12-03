# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | Your SQL queries go here. |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Week 3 – Day 12: SQL and Python basics

- **`sql/data-quality.sql`**: one SQL query per data rule for `data/shop.db`. Each query finds the rows that break its rule, so no rows means the rule holds. A comment above each query says which rule it checks and what I found.
- **`python_basics/`**: practice files from the Python video, covering dictionaries, functions and conditionals. Run one with `python python_basics/dictionaries.py`.
- **`src/profile_validator.py`**: my Week 2 TypeScript profile validator, ported to Python. `is_notified()` returns `False` when `settings` or `notifications` is missing, without crashing. Run it with `python src/profile_validator.py`.

Activate the virtual environment first: `source venv/bin/activate`.

## Week 3 – Day 13: pytest

Run all tests from the repo folder with the virtual environment on:

    source venv/bin/activate
    pytest -v

Run one file with, for example, `pytest -v tests/test_cart.py`.

- **`tests/test_pytest_basics.py`**: code-along from the pytest video, covering assertions, `pytest.raises` and parametrized tests.
- **`tests/test_profile_validator.py`**: one parametrized test for `is_notified()`, with five cases: notifications on, no settings, empty settings, settings set to None, and notifications off.
- **`tests/test_api.py`**: tests for `GET /products` on the Toolshop API. Checks the status is 200, the total is above 0 (not a fixed number, since the catalogue changes), and the first product has a name and a price.
- **`tests/test_cart.py`**: cart API tests using the `cart` fixture, which creates a cart before each test and deletes it afterwards, even if the test fails.
- **`tests/test_shop_data.py`**: the data rules from `sql/data-quality.sql` as tests, using the read-only `db` fixture for `data/shop.db`.
- **`tests/conftest.py`**: the `cart` and `db` fixtures.

Some tests fail on purpose because they find real problems:
- `test_missing_quantity_is_rejected` fails because the API returns 404 instead of 422 when quantity is missing.
- Four data rule tests fail because `shop.db` has orders with no customer, shared emails, quantities below 1 and orders with no items.
