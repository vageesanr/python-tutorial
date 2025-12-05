#!/usr/bin/env python3
"""
Lesson 6: Advanced Python Features
===================================
Context managers, iterators, and more
"""

print("=" * 50)
print("LESSON 6: ADVANCED FEATURES")
print("=" * 50)

# 1. CONTEXT MANAGERS (with statement)
# -------------------------------------
print("\n1. Context Managers:")

# We've seen this with files
with open("temp.txt", "w") as f:
    f.write("Hello")
# File is automatically closed here

# Creating your own context manager
class DatabaseConnection:
    def __enter__(self):
        print("  Opening database connection...")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        print("  Closing database connection...")
        return False  # Don't suppress exceptions
    
    def query(self, sql):
        return f"Results for: {sql}"

print("Using custom context manager:")
with DatabaseConnection() as db:
    result = db.query("SELECT * FROM users")
    print(f"  {result}")


# 2. ITERATORS AND ITERABLES
# ---------------------------
print("\n2. Iterators:")

# Any object that implements __iter__() and __next__()
class Countdown:
    def __init__(self, start):
        self.current = start
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

print("Custom iterator:")
for num in Countdown(5):
    print(f"  {num}")


# 3. GENERATORS (Easier than iterators)
# --------------------------------------
print("\n3. Generators:")

def fibonacci(n):
    """Generate Fibonacci sequence"""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

print("Fibonacci generator:")
for num in fibonacci(10):
    print(f"  {num}", end=" ")
print()

# Generator expressions
squares = (x**2 for x in range(10))
print(f"Generator expression: {list(squares)}")


# 4. UNPACKING AND DESTRUCTURING
# -------------------------------
print("\n4. Unpacking:")

# Basic unpacking
a, b, c = [1, 2, 3]
print(f"a={a}, b={b}, c={c}")

# Extended unpacking with *
first, *middle, last = [1, 2, 3, 4, 5]
print(f"first={first}, middle={middle}, last={last}")

# Dictionary unpacking
def print_person(name, age, city):
    print(f"  {name}, {age}, from {city}")

person = {"name": "Alice", "age": 30, "city": "NYC"}
print_person(**person)  # Unpacks dict as keyword arguments

# Swapping variables (no temp variable needed!)
x, y = 10, 20
x, y = y, x
print(f"After swap: x={x}, y={y}")


# 5. LIST/DICT/SET OPERATIONS
# ----------------------------
print("\n5. Advanced Collection Operations:")

# Merging dictionaries
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = {**dict1, **dict2}  # Python 3.5+
print(f"Merged dict: {merged}")

# Dictionary comprehension with condition
numbers = {"a": 1, "b": 2, "c": 3, "d": 4}
evens = {k: v for k, v in numbers.items() if v % 2 == 0}
print(f"Even values: {evens}")

# any() and all()
numbers_list = [2, 4, 6, 8]
print(f"All even? {all(n % 2 == 0 for n in numbers_list)}")
print(f"Any odd? {any(n % 2 == 1 for n in numbers_list)}")


# 6. FUNCTIONAL PROGRAMMING TOOLS
# --------------------------------
print("\n6. Functional Programming:")

from functools import reduce, partial

# reduce - apply function cumulatively
numbers = [1, 2, 3, 4, 5]
product = reduce(lambda x, y: x * y, numbers)
print(f"Product: {product}")

# partial - create function with pre-filled arguments
def power(base, exponent):
    return base ** exponent

square = partial(power, exponent=2)
cube = partial(power, exponent=3)

print(f"Square of 5: {square(5)}")
print(f"Cube of 5: {cube(5)}")


# 7. DATACLASSES (Python 3.7+)
# -----------------------------
print("\n7. Dataclasses:")

from dataclasses import dataclass, field

@dataclass
class Product:
    name: str
    price: float
    quantity: int = 0
    tags: list = field(default_factory=list)
    
    def total_value(self):
        return self.price * self.quantity

# Automatically generates __init__, __repr__, __eq__, etc.
product = Product("Laptop", 999.99, 5, ["electronics", "computers"])
print(product)
print(f"Total value: ${product.total_value()}")


# 8. TYPE HINTS AND ANNOTATIONS
# ------------------------------
print("\n8. Type Hints:")

from typing import List, Dict, Optional, Union, Tuple

def process_items(items: List[str]) -> Dict[str, int]:
    """Process items and return their lengths"""
    return {item: len(item) for item in items}

def find_user(user_id: int) -> Optional[Dict[str, str]]:
    """Return user or None if not found"""
    if user_id == 1:
        return {"name": "Alice", "email": "alice@example.com"}
    return None

result = process_items(["apple", "banana", "cherry"])
print(f"Item lengths: {result}")

user = find_user(1)
print(f"User: {user}")


# 9. ENUM (Enumerations)
# ----------------------
print("\n9. Enumerations:")

from enum import Enum, auto

class Status(Enum):
    PENDING = auto()
    APPROVED = auto()
    REJECTED = auto()

class Color(Enum):
    RED = "#FF0000"
    GREEN = "#00FF00"
    BLUE = "#0000FF"

status = Status.APPROVED
print(f"Status: {status}")
print(f"Status name: {status.name}")
print(f"Status value: {status.value}")

print(f"Red color code: {Color.RED.value}")


# 10. MAGIC METHODS (Dunder methods)
# -----------------------------------
print("\n10. Magic Methods:")

class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        return f"Vector({self.x}, {self.y})"
    
    def __repr__(self):
        return f"Vector(x={self.x}, y={self.y})"
    
    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)
    
    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
    
    def __len__(self):
        return int((self.x**2 + self.y**2)**0.5)

v1 = Vector(3, 4)
v2 = Vector(1, 2)
v3 = v1 + v2

print(f"v1: {v1}")
print(f"v2: {v2}")
print(f"v1 + v2: {v3}")
print(f"Length of v1: {len(v1)}")


# EXERCISES
# ---------
print("\n" + "=" * 50)
print("EXERCISES")
print("=" * 50)

# Exercise 1: Create a context manager for timing code execution

# Exercise 2: Write a generator that yields all prime numbers up to n

# Exercise 3: Create a dataclass for a Book with validation
# (price must be positive, ISBN must be 13 digits)

print("\nUncomment and implement the exercises!")
print("Run this file with: python3 lesson_06_advanced.py")
