my_list = [1, 2, 3, 4, 5]
addition = 0

for number in my_list:
    print("Current number:", number)
    addition += number
print("The sum is:", addition)

for index, number in enumerate(list(range(10))):
    print(number, index)
