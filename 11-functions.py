def hello(greet="Hello", name="World"):
    print(f"{greet}, {name}!")


hello("Hello", "Alice")
hello("Hi", "Bob")
hello()
hello(name="Charlie", greet="Greetings")


def big_function(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)


big_function(1, 2, 3, a=4, b=5)
