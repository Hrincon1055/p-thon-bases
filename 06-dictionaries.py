user = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "email": "alice@example.com",
    (19.12, -99.23): "coordinates",
}
user["age"] = 31
user["profession"] = "Engineer"
print(user)
print(user["email"])

# values, items and keys
print(user.values())
print(user.items())
print(user.keys())
