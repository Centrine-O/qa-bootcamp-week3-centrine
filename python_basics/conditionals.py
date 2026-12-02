x = 7
y = 8

# if / elif / else (elif is Python's "else if")
if x > y:
    print(f'{x} is greater than {y}')
elif x == y:
    print(f'{x} is equal to {y}')
else:
    print(f'{y} is greater than {x}')

# Nested if
if x > 2:
    if x <= 10:
        print(f'{x} is greater than 2 and less than or equal to 10')

# Logical operators: and, or, not (instead of &&, ||, !)
if x > 2 and x <= 10:
    print(f'{x} is between 3 and 10')

if x > 2 or x <= 10:
    print('At least one condition is true')

if not x == y:
    print(f'{x} is not equal to {y}')

# Membership: in / not in
numbers = [1, 2, 3, 4, 5]
if x not in numbers:
    print(f'{x} is not in {numbers}')

# Identity: is / is not, which is how you check for None
email = None
if email is None:
    print('No email on file')
