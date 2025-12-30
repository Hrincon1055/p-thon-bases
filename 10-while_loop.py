counter = 1

while counter <= 5:
    print(f"Number: {counter}")
    counter += 1
else:
    print("Loop has finished executing.")


response = ""
while response.lower() != "bye":
    response = input("Say something (type 'bye' to exit): ")
else:
    print("Goodbye!")
