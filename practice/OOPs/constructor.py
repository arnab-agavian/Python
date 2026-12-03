# constructor in Python is a special method that is automatically called when an object of a class is created. 
# It is used to initialize the attributes of the class. 
# The constructor method in Python is defined using the `__init__` method.

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def greet(self):
        return f"Hello, my name is {self.name} and I am {self.age} years old."
object = Person("Alice", 30)
print(object.greet())  # Output: Hello, my name is Alice and I am 30 years old.