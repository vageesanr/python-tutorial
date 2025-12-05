#!/usr/bin/env python3
"""
Lesson 5: Modules and Packages
===============================
Organizing code and using libraries
"""

print("=" * 50)
print("LESSON 5: MODULES AND PACKAGES")
print("=" * 50)

# 1. IMPORTING MODULES
# --------------------
print("\n1. Importing Modules:")

# Standard library imports
import math
import random
import datetime

print(f"Pi: {math.pi}")
print(f"Square root of 16: {math.sqrt(16)}")
print(f"Random number: {random.randint(1, 100)}")
print(f"Current time: {datetime.datetime.now()}")

# Import specific items
from math import sqrt, pow
print(f"Using imported sqrt: {sqrt(25)}")

# Import with alias
import datetime as dt
now = dt.datetime.now()
print(f"Now with alias: {now}")

# Import all (not recommended in production)
# from math import *


# 2. COMMONLY USED STANDARD LIBRARY MODULES
# ------------------------------------------
print("\n2. Common Standard Library Modules:")

# os - Operating system interface
import os
print(f"Current directory: {os.getcwd()}")
print(f"Environment variable PATH exists: {'PATH' in os.environ}")

# sys - System-specific parameters
import sys
print(f"Python version: {sys.version}")
print(f"Platform: {sys.platform}")

# json - JSON encoding/decoding
import json
data = {"name": "Alice", "age": 30, "skills": ["Python", "Java"]}
json_string = json.dumps(data, indent=2)
print(f"JSON:\n{json_string}")

parsed = json.loads(json_string)
print(f"Parsed back: {parsed}")

# collections - Specialized container datatypes
from collections import Counter, defaultdict, namedtuple

# Counter - count occurrences
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
word_count = Counter(words)
print(f"\nWord count: {word_count}")
print(f"Most common: {word_count.most_common(2)}")

# defaultdict - dict with default values
scores = defaultdict(int)  # Default value is 0
scores["Alice"] += 10
scores["Bob"] += 5
print(f"Scores: {dict(scores)}")

# namedtuple - tuple with named fields (like a simple class)
Point = namedtuple("Point", ["x", "y"])
p = Point(10, 20)
print(f"Point: x={p.x}, y={p.y}")


# 3. FILE I/O
# -----------
print("\n3. File I/O:")

# Writing to a file
with open("example.txt", "w") as file:
    file.write("Hello from Python!\n")
    file.write("This is line 2\n")
    file.write("This is line 3\n")

print("File written: example.txt")

# Reading from a file
with open("example.txt", "r") as file:
    content = file.read()
    print(f"File content:\n{content}")

# Reading line by line
print("Reading line by line:")
with open("example.txt", "r") as file:
    for line_num, line in enumerate(file, 1):
        print(f"  Line {line_num}: {line.strip()}")

# The 'with' statement ensures file is closed automatically
# (like try-with-resources in Java)


# 4. EXCEPTION HANDLING
# ----------------------
print("\n4. Exception Handling:")

# Try-except (like try-catch in Java)
try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error caught: {e}")

# Multiple exceptions
try:
    numbers = [1, 2, 3]
    print(numbers[10])
except IndexError:
    print("Index out of range")
except ValueError:
    print("Value error")
except Exception as e:  # Catch all (like catch(Exception e) in Java)
    print(f"Unexpected error: {e}")

# Try-except-else-finally
try:
    value = int("42")
except ValueError:
    print("Not a number")
else:
    print(f"Successfully parsed: {value}")  # Runs if no exception
finally:
    print("This always runs")  # Like finally in Java


# 5. CREATING YOUR OWN MODULE
# ---------------------------
print("\n5. Creating Your Own Module:")

# Create a simple module file
module_content = '''"""
My custom utilities module
"""

def add(a, b):
    """Add two numbers"""
    return a + b

def multiply(a, b):
    """Multiply two numbers"""
    return a * b

PI = 3.14159

class Calculator:
    """Simple calculator class"""
    def __init__(self):
        self.result = 0
    
    def add(self, value):
        self.result += value
        return self.result
'''

with open("my_utils.py", "w") as f:
    f.write(module_content)

print("Created module: my_utils.py")

# Import and use your module
import my_utils

print(f"Using my_utils.add: {my_utils.add(5, 3)}")
print(f"Using my_utils.PI: {my_utils.PI}")

calc = my_utils.Calculator()
calc.add(10)
calc.add(5)
print(f"Calculator result: {calc.result}")


# 6. PACKAGE STRUCTURE
# --------------------
print("\n6. Package Structure:")

print("""
Python packages are directories with __init__.py file:

mypackage/
    __init__.py
    module1.py
    module2.py
    subpackage/
        __init__.py
        module3.py

Usage:
    import mypackage.module1
    from mypackage.subpackage import module3
""")


# 7. USEFUL THIRD-PARTY LIBRARIES
# --------------------------------
print("\n7. Popular Third-Party Libraries:")

print("""
Install with pip (like Maven/Gradle for Java):
    pip install <package-name>

Popular libraries:
    - requests: HTTP library (better than urllib)
    - numpy: Numerical computing
    - pandas: Data analysis
    - flask/django: Web frameworks
    - pytest: Testing framework
    - sqlalchemy: Database ORM
    - pillow: Image processing
    - beautifulsoup4: Web scraping
    - matplotlib: Data visualization
""")


# EXERCISES
# ---------
print("\n" + "=" * 50)
print("EXERCISES")
print("=" * 50)

# Exercise 1: Create a module with functions to convert between
# different units (miles to km, fahrenheit to celsius, etc.)

# Exercise 2: Write a program that reads a text file and counts
# the frequency of each word (case-insensitive)

# Exercise 3: Create a simple JSON-based contact book that can
# save and load contacts from a file

print("\nUncomment and implement the exercises!")
print("Run this file with: python3 lesson_05_modules.py")
