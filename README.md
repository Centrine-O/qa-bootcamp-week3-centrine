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

A full run should end with `34 passed, 19 xfailed` (see Day 15 below for the expected failures). Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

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

## Week 3 – Day 14: testing AI

There are two kinds of tests in this repo:

- **Regression tests in `tests/`.** Run them with `pytest`. These include `tests/test_agent.py`, which checks the mock support agent's tool calls, not just its final answer.
- **Experiments in `experiments/`.** Run them with `pytest experiments/`. These compare my checks of the returns chatbot against my own labels, so a failure means my check and my judgement disagree, not that the code is broken.

What's new today:

- **`experiments/test_chatbot_rules.py`**: my labels for all 20 chatbot answers, a key-phrase `rule_check()`, a test that compares the two, and a pass-at-k test that asks question 1 ten times and expects at least 8 good answers.
- **`experiments/test_chatbot_similarity.py`**: scores each answer against the matching policy line with `difflib`, using a threshold of 0.65.
- **`tests/test_agent.py`**: four parametrized checks for five agent requests: the right tools and no forbidden tool, the exact arguments, every order's status afterwards, and the number of steps.

Tests that fail on purpose:
- Nine agent tests fail because the agent has real defects: it refunds a delivered order instead of refusing to cancel it, cancels an order when only asked for its status, sends the refund amount as text, and takes 6 steps to cancel an order.
- The experiment failures show where my rule check and similarity metric disagree with my labels, and question 1 passes fewer than 8 of 10 times.

## Week 3 – Day 15: Capstone and an honest suite

### How to run the tests

    source venv/bin/activate
    pytest -rx                # regression tests in tests/, with the reason for every expected failure
    pytest experiments/       # Thursday's chatbot experiments, kept out of the regression suite

Expected result: **34 passed, 19 xfailed, 0 failed.**

### Capstone test files

- **`tests/test_capstone_api.py`**: Toolshop API cart quantities, based on the API docs. A zero or negative quantity must be rejected with 422 and leave the cart empty, and updating a quantity must change the stored quantity, with a response that matches the docs.
- **`tests/test_capstone_data.py`**: my data integrity rules for `shop.db` (read-only). Every order's total must equal the sum of its items, and every order item must have a quantity above zero and point to an order and a product that exist.

The other files in `tests/` are described in the Day 13 and Day 14 sections above.

### Tests expected to fail (strict xfail)

Every failing test is a known defect in the thing being tested, not a mistake in the test, so each is marked `xfail(strict=True)` with a reason naming the defect:

- **API:** a zero, negative or missing quantity returns 404 instead of the documented 422. The update quantity response is `{"result": "item added or updated"}`, but the docs say `{"success": true}`.
- **Database:** order 57's total is 10.00 more than its items, orders 1, 24 and 48 have no matching customer, 2 emails are shared, 4 order items have quantities below 1, and orders 11 and 36 have no items.
- **Agent:** it refunds delivered order 2002 instead of refusing to cancel it, cancels order 1003 when asked for its status, sends the refund amount as text, and uses more steps than needed.

`strict=True` means that if a marked test starts passing, pytest reports it as a failure instead of a quiet pass, which is useful because it tells us the defect may have been fixed and the marker needs removing, so a fixed defect never goes unnoticed.

The earlier sections above say some tests "fail on purpose". Those tests are now marked as strict expected failures.
