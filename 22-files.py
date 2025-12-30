try:
    with open("example.txt", mode="w") as file:
        text = file.write("Hello, World!\n")
    with open("example.txt", mode="r") as file:
        print(file.readlines())
    with open("example.txt", mode="r+") as file:
        print(file.readlines())
        text = file.write("Henry Rincon!\n")
    with open("example.txt", mode="a") as file:
        text = file.write("123\n")
        print(text)
except FileNotFoundError:
    print("The file does not exist.")
except Exception as e:
    print(f"An error occurred: {e}")
