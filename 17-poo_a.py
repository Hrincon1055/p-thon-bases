class BankAccount:
    def __init__(self, owner, initial_balance=0):
        self.owner = owner  # Public attribute
        self.__balance = initial_balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount
        else:
            print("Insufficient funds or invalid amount")

    def check_balance(self):
        return f"{self.owner}'s balance is: ${self.__balance}"


account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(700)
print(account.check_balance())
