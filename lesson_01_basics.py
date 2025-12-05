#!/usr/bin/env python3
"""
Lesson 1: Python Basics for Java Developers
============================================
"""

print("=" * 50)
print("LESSON 1: BASICS")
print("=" * 50)

# 1. VARIABLES AND TYPES
# ----------------------
# Java: String name = "John";
# Python: No type declaration needed (dynamic typing)

print("\n1. Variables and Types:")
name = "John"
age = 30
height = 5.9
is_developer = True

print(f"Name: {name} (type: {type(name).__name__})")
print(f"Age: {age} (type: {type(age).__name__})")
print(f"Height: {height} (type: {type(height).__name__})")
print(f"Is Developer: {is_developer} (type: {type(is_developer).__name__})")

# Type hints (optional, like Java generics)
def greet(name: str) -> str:
    return f"Hello, {name}!"

print(f"\n{greet('Python Developer')}")


# 2. STRINGS
# ----------
print("\n2. String Operations:")

# Java: String.format() or +
# Python: f-strings (Python 3.6+), format(), or +
message = f"My name is {name} and I'm {age} years old"
print(message)

# Multi-line strings (like Java text blocks)
multi_line = """
This is a
multi-line string
in Python
"""
print(multi_line)

# String methods
text = "  Hello World  "
print(f"Original: '{text}'")
print(f"Strip: '{text.strip()}'")
print(f"Upper: '{text.upper()}'")
print(f"Replace: '{text.replace('World', 'Python')}'")
print(f"Split: {text.strip().split()}")


# 3. CONTROL FLOW
# ---------------
print("\n3. Control Flow:")

# If-else (note: no parentheses, uses indentation instead of braces)
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:  # Java: else if
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

print(f"Score: {score}, Grade: {grade}")

# Ternary operator
# Java: String result = (x > 5) ? "big" : "small";
x = 10
result = "big" if x > 5 else "small"
print(f"x={x} is {result}")


# 4. LOOPS
# --------
print("\n4. Loops:")

# For loop (more like Java's enhanced for loop)
print("For loop with range:")
for i in range(5):  # 0 to 4
    print(f"  i = {i}")

print("\nFor loop with list:")
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"  {fruit}")

# While loop (similar to Java)
print("\nWhile loop:")
count = 0
while count < 3:
    print(f"  count = {count}")
    count += 1  # Note: no count++ in Python


# 5. NONE (Java's null)
# ---------------------
print("\n5. None (Java's null):")

value = None
if value is None:  # Use 'is' for None checks, not ==
    print("Value is None")

# Default parameter values
def say_hello(name=None):
    if name is None:
        name = "Guest"
    return f"Hello, {name}!"

print(say_hello())
print(say_hello("Alice"))


# 6. INPUT/OUTPUT
# ---------------
print("\n6. Input/Output:")
print("This is print() - like System.out.println()")

# Uncomment to test interactive input:
# user_input = input("Enter your name: ")
# print(f"You entered: {user_input}")


# EXERCISES
# ---------
print("\n" + "=" * 50)
print("EXERCISES")
print("=" * 50)

# Exercise 1: Create variables for a person (name, age, city)
# and print them in a formatted string

# Exercise 2: Write a function that takes a temperature in Celsius
# and returns "Hot" if > 30, "Warm" if 20-30, "Cold" if < 20

# Exercise 3: Use a for loop to print numbers 1-10, but skip 5

print("\nUncomment the exercises above and implement them!")
print("Run this file with: python3 lesson_01_basics.py")
