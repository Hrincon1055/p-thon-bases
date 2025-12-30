from abc import ABC, abstractmethod


class BankAccount(ABC):
    def __init__(self, owner, initial_balance=0):
        self.owner = owner  # Public attribute
        self.__balance = initial_balance  # Private attribute

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    def _get_balance(self):  # Protected method
        return self.__balance

    def _set_balance(self, new_balance):  # Protected method
        self.__balance = new_balance

    @abstractmethod
    def withdraw(self, amount):
        pass  # Abstract method

    def check_balance(self):
        return f"{self.owner}'s balance is: ${self.__balance}"


class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        penalty = amount * 0.05
        total = amount + penalty
        if total <= self._get_balance():
            self._set_balance(self._get_balance() - total)
        else:
            print("Insufficient funds including penalty")


class PayrollAccount(BankAccount):
    def withdraw(self, amount):
        if amount <= self._get_balance():
            self._set_balance(self._get_balance() - amount)
        else:
            print("Insufficient funds")


# Example usage
savings = SavingsAccount("Bob", 2000)
savings.deposit(300)
savings.withdraw(500)
print(savings.check_balance())
payroll = PayrollAccount("Charlie", 1500)
payroll.deposit(400)
payroll.withdraw(1000)
print(payroll.check_balance())
