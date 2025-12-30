class Person:
    species = "Humano"  # Class attribute

    def __init__(self, name, age):  # Instance attributes
        self.name = name
        self.age = age
        self._energy = 100  # Protected attribute
        self.__social_security_number = "123-45-6789"  # Private attribute

    def work(self):
        return f"{self.name} is working."

    def _waste_energy(self, quantity):  # Protected method
        self._energy -= quantity
        return self._energy

    def __generate_social_security_number(self):  # Private method
        return f"SSN-{self.name}-{self.age}"


person1 = Person("Alice", 30)
person2 = Person("Bob", 25)
print(person1.name)
print(person2.name)

print(person1.work())
print(person1._waste_energy(10))
print(person2.work())
print(
    person1._Person__social_security_number
)  # Accessing private attribute using name mangling
print(
    person2._Person__generate_social_security_number()
)  # Accessing private method using name mangling
