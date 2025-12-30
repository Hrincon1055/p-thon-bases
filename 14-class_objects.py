class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def work(self):
        return f"{self.name} is working."


person1 = Person("Alice", 30)
person2 = Person("Bob", 25)
print(person1.name)
print(person2.name)

print(person1.work())
print(person2.work())
