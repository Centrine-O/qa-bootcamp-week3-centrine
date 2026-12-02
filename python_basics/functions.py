# A function: def, a name, parameters, then an indented body (no braces)
def say_hello(name='Sam'):
    print(f'Hello {name}')

say_hello('John Doe')
say_hello()

# Return a value
def get_sum(num1, num2):
    total = num1 + num2
    return total

print(get_sum(3, 4))

# Type hints, like TypeScript types (Python doesn't enforce them at runtime)
def calculate_tax(income: float, tax_year: int = 2022) -> float:
    if tax_year < 2022:
        return income * 1.2
    return income * 1.3

print(calculate_tax(10_000))
print(calculate_tax(10_000, 2021))

# A lambda is a short one-line function, like an arrow function in TypeScript
get_sum_lambda = lambda num1, num2: num1 + num2
print(get_sum_lambda(10, 3))
