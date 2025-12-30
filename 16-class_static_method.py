class Person:
    specie = "Human"

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def change_specie(cls, new_specie):
        cls.specie = new_specie

    @staticmethod
    def is_adult(age):
        return age >= 18


Person.change_specie("Cyborg")
person1 = Person("Alice", 30)
person2 = Person("Bob", 25)


print(f"{person1.name} is a {person1.specie} aged {person1.age}.")
print(Person.is_adult(person1.age))
print(person1.is_adult(15))
