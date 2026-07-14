spam = {
    'a': 10,
    'b': 20,
    'c': 30,
}

new_items = [
    ('c', 100), # will NOT overwrite existing value,
    ('d', 200),
    ('e', 300),
]

for letter, value in new_items:
    spam.setdefault(letter, value)
print(f"{spam = }")
