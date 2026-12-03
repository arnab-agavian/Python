# inheritance in python is a mechanism that allows a class (called a child or subclass) to 
# inherit attributes and methods from another class (called a parent or superclass). 
# This promotes code reusability and establishes a relationship between classes.

class Parent:
    def __init__(self, name):
        self.name = name

    def greet(self):
        return f"Hello from {self.name}!"

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old."

# Create instances of Parent and Child
parent = Parent("Alice")
child = Child("Bob", 10)
child.parent_name = parent.name  # Accessing parent's attribute from child instance

# Call methods on both instances
print(parent.greet())  # Output: Hello from Alice!
print(child.greet())   # Output: Hello from Bob!
print(child.introduce())  # Output: Hi, I'm Bob and I'm 10 years old.
print(f"Child's parent name: {child.parent_name}")  # Output: Child's parent name: Alice

# multiple inheritance in python is a feature that allows a class to inherit attributes and methods from more than one parent class.

class Parent1:
    def method1(self):
        return "Method from Parent1"

class Parent2:
    def method2(self):
        return "Method from Parent2"

class Child(Parent1, Parent2):
    def __init__(self, name):
        self.name = name

    def introduce(self):
        return f"Hi, I'm {self.name}."

# Create an instance of Child
child = Child("Charlie")

# Call methods from both parent classes
print(child.method1())  # Output: Method from Parent1
print(child.method2())  # Output: Method from Parent2
print(child.introduce())  # Output: Hi, I'm Charlie.


# static method in python is a method that belongs to a class rather than an instance of the class.

class MyClass:
    @staticmethod
    def static_method():
        return "This is a static method."

# Call the static method on the class (not an instance)
print(MyClass.static_method())  # Output: This is a static method.

# class method in python is a method that takes the instance of the class as its first parameter (usually named self).

class MyClass:
    def __init__(self, name):
        self.name = name

    @classmethod
    def class_method(cls, name):
        return f"Dictionary of class method: {cls.__name__}, Name: {name}"
    @classmethod
    def another_class_method(cls, name):
        return f"This is another class method. Accessing: {name}"

# Call the class method on the class (not an instance)
print(MyClass.class_method("Alice"))  # Output: This is a class method. Accessing: Alice
print(MyClass.another_class_method("Bob"))  # Output: This is another class method. Accessing: Bob