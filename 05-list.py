list_numbers = [1, 2, 3, 4, 5]
list_letters = ["a", "b", "c", "d", "e"]
list_mixed = [1, "b", 3.5, True, None, [1, 2, 3]]

shopping_cart = ["Laptop", "Laptop", "Mouse", "Keyboard", "Monitor"]

print(shopping_cart)

# Methods
# append
shopping_cart.append("USB Cable")
print(shopping_cart)
# remove
shopping_cart.remove("Mouse")
print(shopping_cart)
# count
print(shopping_cart.count("Laptop"))
# copy
new_cart = shopping_cart.copy()
print(new_cart)
