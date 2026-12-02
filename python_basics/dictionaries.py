# A dictionary is like a TypeScript object: key/value pairs
person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30
}

# Read a value by its key
print(person['first_name'])

# .get() returns None instead of crashing when a key is missing
print(person.get('last_name'))
print(person.get('email'))

# Add or change a key
person['phone'] = '555-555-5555'

# Get keys, and key/value pairs
print(person.keys())
print(person.items())

# Copy, then change the copy only
person2 = person.copy()
person2['city'] = 'Nairobi'

# Remove keys
del person['age']
person.pop('phone')

print(person)
print(person2)
print(len(person2))

# A list of dictionaries
people = [
    {'name': 'Martha', 'age': 30},
    {'name': 'Kevin', 'age': 25}
]
print(people[1]['name'])
