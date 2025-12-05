#!/usr/bin/env python3
"""
Lesson 4: Functions and Functional Programming
===============================================
First-class functions, lambdas, decorators, and more
"""

print("=" * 50)
print("LESSON 4: FUNCTIONS")
print("=" * 50)

# 1. BASIC FUNCTIONS
# ------------------
print("\n1. Basic Functions:")

def greet(name):
    """This is a docstring - like Javadoc"""
    return f"Hello, {name}!"

print(greet("Python"))

# Multiple return values (returns a tuple)
def get_min_max(numbers):
    return min(numbers), max(numbers)

minimum, maximum = get_min_max([1, 5, 3, 9, 2])
print(f"Min: {minimum}, Max: {maximum}")


# 2. DEFAULT PARAMETERS
# ----------------------
print("\n2. Default Parameters:")

def power(base, exponent=2):
    return base ** exponent

print(f"2^2 = {power(2)}")
print(f"2^3 = {power(2, 3)}")
print(f"5^2 = {power(5)}")


# 3. KEYWORD ARGUMENTS
# --------------------
print("\n3. Keyword Arguments:")

def create_profile(name, age, city="Unknown", country="Unknown"):
    return f"{name}, {age} years old, from {city}, {country}"

# Positional
print(create_profile("Alice", 30, "NYC", "USA"))

# Mixed positional and keyword
print(create_profile("Bob", 25, city="LA"))

# All keyword (order doesn't matter!)
print(create_profile(city="London", name="Charlie", age=35, country="UK"))


# 4. VARIABLE ARGUMENTS (*args and **kwargs)
# -------------------------------------------
print("\n4. Variable Arguments:")

# *args - variable number of positional arguments (like varargs in Java)
def sum_all(*args):
    """Sum any number of arguments"""
    return sum(args)

print(f"Sum: {sum_all(1, 2, 3, 4, 5)}")

# **kwargs - variable number of keyword arguments
def print_info(**kwargs):
    """Print all keyword arguments"""
    for key, value in kwargs.items():
        print(f"  {key}: {value}")

print("Person info:")
print_info(name="Alice", age=30, city="NYC", job="Engineer")

# Combining all parameter types
def complex_function(required, *args, default="default", **kwargs):
    print(f"Required: {required}")
    print(f"Args: {args}")
    print(f"Default: {default}")
    print(f"Kwargs: {kwargs}")

print("\nComplex function:")
complex_function("must have", 1, 2, 3, default="custom", extra="info", more="data")


# 5. LAMBDA FUNCTIONS (Anonymous functions)
# ------------------------------------------
print("\n5. Lambda Functions:")

# Java: (x, y) -> x + y
# Python:
add = lambda x, y: x + y
print(f"Lambda add: {add(5, 3)}")

# Commonly used with map, filter, sorted
numbers = [1, 5, 3, 9, 2, 8, 4]

squared = list(map(lambda x: x ** 2, numbers))
evens = list(filter(lambda x: x % 2 == 0, numbers))
sorted_desc = sorted(numbers, key=lambda x: -x)

print(f"Squared: {squared}")
print(f"Evens: {evens}")
print(f"Sorted descending: {sorted_desc}")

# Sorting complex objects
people = [
    {"name": "Alice", "age": 30},
    {"name": "Bob", "age": 25},
    {"name": "Charlie", "age": 35}
]

sorted_by_age = sorted(people, key=lambda p: p["age"])
print(f"Sorted by age: {sorted_by_age}")


# 6. FIRST-CLASS FUNCTIONS
# -------------------------
print("\n6. First-Class Functions:")

# Functions are objects - can be assigned, passed, returned

def apply_operation(x, y, operation):
    """Apply a function to two numbers"""
    return operation(x, y)

def multiply(a, b):
    return a * b

result = apply_operation(5, 3, multiply)
print(f"Apply multiply: {result}")

result = apply_operation(5, 3, lambda a, b: a - b)
print(f"Apply lambda subtract: {result}")


# 7. CLOSURES
# -----------
print("\n7. Closures:")

def make_multiplier(factor):
    """Returns a function that multiplies by factor"""
    def multiplier(x):
        return x * factor
    return multiplier

times_2 = make_multiplier(2)
times_5 = make_multiplier(5)

print(f"5 * 2 = {times_2(5)}")
print(f"5 * 5 = {times_5(5)}")


# 8. DECORATORS (Advanced but very useful!)
# ------------------------------------------
print("\n8. Decorators:")

# A decorator is a function that wraps another function
def log_call(func):
    """Decorator that logs function calls"""
    def wrapper(*args, **kwargs):
        print(f"  Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"  {func.__name__} returned {result}")
        return result
    return wrapper

@log_call  # Same as: add_numbers = log_call(add_numbers)
def add_numbers(a, b):
    return a + b

print("Decorated function:")
result = add_numbers(3, 5)

# Practical decorator example
def timer(func):
    """Decorator that times function execution"""
    import time
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"  {func.__name__} took {(end - start) * 1000:.2f}ms")
        return result
    return wrapper

@timer
def slow_function():
    import time
    time.sleep(0.1)
    return "Done"

print("\nTimed function:")
slow_function()


# 9. GENERATOR FUNCTIONS (Memory efficient)
# ------------------------------------------
print("\n9. Generator Functions:")

# Regular function - returns all at once
def get_numbers_list(n):
    result = []
    for i in range(n):
        result.append(i)
    return result

# Generator function - yields one at a time
def get_numbers_generator(n):
    for i in range(n):
        yield i  # Pauses here and resumes on next iteration

# Generators are memory efficient for large datasets
print("Generator:")
gen = get_numbers_generator(5)
for num in gen:
    print(f"  {num}")

# Generator expression (like list comprehension)
squares_gen = (x ** 2 for x in range(5))
print(f"Generator expression: {list(squares_gen)}")


# 10. RECURSION
# -------------
print("\n10. Recursion:")

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(f"Factorial of 5: {factorial(5)}")

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

print(f"Fibonacci sequence: {[fibonacci(i) for i in range(10)]}")


# EXERCISES
# ---------
print("\n" + "=" * 50)
print("EXERCISES")
print("=" * 50)

# Exercise 1: Write a function that takes a list of numbers and returns
# a dictionary with 'sum', 'average', 'min', and 'max'

# Exercise 2: Create a decorator that caches function results
# (memoization) to avoid recomputing

# Exercise 3: Write a generator function that yields prime numbers

# Exercise 4: Create a function that takes a list of functions and
# applies them all to a given value

print("\nUncomment and implement the exercises!")
print("Run this file with: python3 lesson_04_functions.py")
