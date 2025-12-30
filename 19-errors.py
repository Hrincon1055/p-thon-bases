def divide_numbers():
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        result = a / b
    except Exception as error:
        print("Type: ", type(error))
        print(f"An error occurred: {error}")
    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")
    except ValueError:
        print("Error: Invalid input type. Please provide numbers.")
    else:
        print(f"The result is: {result}")
    finally:
        print("Execution completed.")


divide_numbers()
