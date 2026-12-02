import pytest


# Code under test: small functions so the tests have something to check
def add(a, b):
    return a + b


def is_even(n):
    return n % 2 == 0


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


# 1:45 Writing your first test and assertion
def test_add_two_numbers():
    assert add(2, 3) == 5


def test_add_negative_numbers():
    assert add(-1, -1) == -2


# 9:35 More assertions
def test_is_even_true_and_false():
    assert is_even(4)
    assert not is_even(5)


def test_value_in_list():
    tools = ["hammer", "pliers", "wrench"]
    assert "pliers" in tools
    assert "drill" not in tools


def test_type_of_result():
    assert isinstance(divide(10, 4), float)


def test_divide_by_zero_raises_error():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(10, 0)


# 18:20 Parameterized testing: one test, many inputs
@pytest.mark.parametrize("a, b, expected", [
    (1, 1, 2),
    (0, 5, 5),
    (-3, 3, 0),
    (2.5, 2.5, 5.0),
])
def test_add_many_inputs(a, b, expected):
    assert add(a, b) == expected
