values = ['a', 'b', 'c']

x, y, z = values  # unpack values (which is an iterable) into individual variables

print(x, y, z)
print()

people = [
    ('Bill', 'Gates', 'Microsoft'),
    ('Steve', 'Jobs', 'Apple'),
    ('Paul', 'Allen', 'Microsoft'),
    ('Larry', 'Ellison', 'Oracle'),
    ('Mark', 'Zuckerberg', 'Facebook'),
    ('Sergey', 'Brin', 'Google'),
    ('Larry', 'Page', 'Google'),
    ('Linux', 'Torvalds', 'Linux'),
]

for row in people:
    first_name, last_name, _ = row  # unpack row into variables
    print(row, first_name, last_name)
print()

for first_name, last_name, _ in people:  # a for loop unpacks if there is more than one variable
    print(first_name, last_name)
print()

state_capitals = [
    ('NC', 'Raleigh'),
    ('VA', 'Richmond'),
    ("NY",  'Albany'),
]

for state, capital in state_capitals:
    print(f"{capital:12} {state}")


fruits = ['pomegranate', 'cherry', 'apricot', 'apple',
'lemon', 'kiwi', 'orange', 'lime', 'watermelon', 'guava',
'papaya', 'fig', 'pear', 'banana', 'tamarind', 'persimmon',
'elderberry', 'peach', 'blueberry', 'lychee', 'grape', 'date' ]

del fruits[1:4]
print(f"{fruits = }")
del fruits[12]
print(f"{fruits = }")

print(f"{'grape' in fruits = }")
print(f"{'durian' in fruits = }")

a = [1, 2, 3]
b = [10, 20, 30]
c = a + b
print(f"{c = }")

