#!/usr/bin/env python3
"""
Lesson 2: Object-Oriented Programming
======================================
Comparing Java and Python OOP concepts
"""

print("=" * 50)
print("LESSON 2: OBJECT-ORIENTED PROGRAMMING")
print("=" * 50)

# 1. BASIC CLASS
# --------------
print("\n1. Basic Class Definition:")

# Java:
# public class Person {
#     private String name;
#     private int age;
#     
#     public Person(String name, int age) {
#         this.name = name;
#         this.age = age;
#     }
# }

# Python:
class Person:
    def __init__(self, name, age):  # Constructor (like Java constructor)
        self.name = name  # self is like 'this' in Java
        self.age = age
    
    def introduce(self):
        return f"Hi, I'm {self.name} and I'm {self.age} years old"
    
    def __str__(self):  # Like Java's toString()
        return f"Person(name={self.name}, age={self.age})"

# Creating objects (no 'new' keyword needed)
person1 = Person("Alice", 30)
person2 = Person("Bob", 25)

print(person1.introduce())
print(person2.introduce())
print(f"String representation: {person1}")


# 2. INHERITANCE
# --------------
print("\n2. Inheritance:")

class Employee(Person):  # Extends Person
    def __init__(self, name, age, employee_id, salary):
        super().__init__(name, age)  # Call parent constructor
        self.employee_id = employee_id
        self.salary = salary
    
    def introduce(self):  # Method overriding
        return f"{super().introduce()} and I work here (ID: {self.employee_id})"
    
    def get_annual_salary(self):
        return self.salary * 12

emp = Employee("Charlie", 35, "E001", 5000)
print(emp.introduce())
print(f"Annual salary: ${emp.get_annual_salary()}")


# 3. ENCAPSULATION
# ----------------
print("\n3. Encapsulation:")

class BankAccount:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number  # Public
        self._balance = balance  # Protected (convention: single underscore)
        self.__pin = "1234"  # Private (name mangling: double underscore)
    
    def deposit(self, amount):
        if amount > 0:
            self._balance += amount
            return True
        return False
    
    def get_balance(self):  # Getter method
        return self._balance
    
    def __str__(self):
        return f"Account {self.account_number}: ${self._balance}"

account = BankAccount("ACC001", 1000)
account.deposit(500)
print(account)
print(f"Balance: ${account.get_balance()}")

# Note: Python doesn't have true private members
# __pin can still be accessed as _BankAccount__pin (but don't do this!)


# 4. PROPERTIES (Python's way of getters/setters)
# ------------------------------------------------
print("\n4. Properties (Better than getters/setters):")

class Rectangle:
    def __init__(self, width, height):
        self._width = width
        self._height = height
    
    @property  # Getter
    def width(self):
        return self._width
    
    @width.setter  # Setter
    def width(self, value):
        if value > 0:
            self._width = value
        else:
            raise ValueError("Width must be positive")
    
    @property
    def area(self):  # Computed property (read-only)
        return self._width * self._height
    
    def __str__(self):
        return f"Rectangle({self._width}x{self._height})"

rect = Rectangle(10, 5)
print(rect)
print(f"Width: {rect.width}")  # Looks like attribute access
print(f"Area: {rect.area}")

rect.width = 15  # Uses setter
print(f"New width: {rect.width}")


# 5. CLASS VARIABLES AND METHODS
# -------------------------------
print("\n5. Class Variables and Methods:")

class Counter:
    count = 0  # Class variable (like static in Java)
    
    def __init__(self, name):
        self.name = name
        Counter.count += 1  # Access class variable
    
    @classmethod  # Class method (like static method in Java)
    def get_count(cls):
        return cls.count
    
    @staticmethod  # Static method (no access to class or instance)
    def is_valid_name(name):
        return len(name) > 0

c1 = Counter("First")
c2 = Counter("Second")
c3 = Counter("Third")

print(f"Total counters created: {Counter.get_count()}")
print(f"Is 'Test' valid? {Counter.is_valid_name('Test')}")


# 6. ABSTRACT CLASSES AND INTERFACES
# -----------------------------------
print("\n6. Abstract Classes:")

from abc import ABC, abstractmethod

class Shape(ABC):  # Abstract base class
    @abstractmethod
    def area(self):
        pass  # Must be implemented by subclasses
    
    @abstractmethod
    def perimeter(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14159 * self.radius

circle = Circle(5)
print(f"Circle area: {circle.area():.2f}")
print(f"Circle perimeter: {circle.perimeter():.2f}")


# 7. MULTIPLE INHERITANCE
# ------------------------
print("\n7. Multiple Inheritance (Python supports this!):")

class Flyable:
    def fly(self):
        return "Flying!"

class Swimmable:
    def swim(self):
        return "Swimming!"

class Duck(Flyable, Swimmable):
    def quack(self):
        return "Quack!"

duck = Duck()
print(duck.fly())
print(duck.swim())
print(duck.quack())


# EXERCISES
# ---------
print("\n" + "=" * 50)
print("EXERCISES")
print("=" * 50)

# Exercise 1: Create a Book class with title, author, and pages
# Add a method to check if it's a "long book" (> 300 pages)

# Exercise 2: Create a Vehicle base class and Car/Motorcycle subclasses
# Each should have different implementations of a start_engine() method

# Exercise 3: Create a Temperature class with a property that converts
# between Celsius and Fahrenheit

print("\nUncomment and implement the exercises!")
print("Run this file with: python3 lesson_02_oop.py")
