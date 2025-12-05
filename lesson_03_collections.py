#!/usr/bin/env python3
"""
Lesson 3: Collections and Data Structures
==========================================
Lists, Tuples, Sets, Dictionaries, and Comprehensions
"""

print("=" * 50)
print("LESSON 3: COLLECTIONS")
print("=" * 50)

# 1. LISTS (like ArrayList in Java)
# ----------------------------------
print("\n1. Lists (Mutable, Ordered):")

# Creating lists
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True]  # Can hold different types
empty = []

print(f"Numbers: {numbers}")
print(f"Mixed types: {mixed}")

# List operations
numbers.append(6)  # Add to end
numbers.insert(0, 0)  # Insert at index
numbers.extend([7, 8])  # Add multiple items
print(f"After modifications: {numbers}")

# Accessing elements
print(f"First element: {numbers[0]}")
print(f"Last element: {numbers[-1]}")  # Negative indexing!
print(f"Slice [2:5]: {numbers[2:5]}")  # Slicing
print(f"Every 2nd element: {numbers[::2]}")

# List methods
numbers_copy = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"\nOriginal: {numbers_copy}")
print(f"Length: {len(numbers_copy)}")
print(f"Max: {max(numbers_copy)}")
print(f"Sum: {sum(numbers_copy)}")
print(f"Count of 1: {numbers_copy.count(1)}")
print(f"Index of 5: {numbers_copy.index(5)}")

numbers_copy.sort()  # In-place sort
print(f"Sorted: {numbers_copy}")

numbers_copy.reverse()
print(f"Reversed: {numbers_copy}")


# 2. TUPLES (Immutable lists)
# ----------------------------
print("\n2. Tuples (Immutable, Ordered):")

# Like final arrays in Java
coordinates = (10, 20)
person = ("Alice", 30, "Engineer")

print(f"Coordinates: {coordinates}")
print(f"Person: {person}")

# Unpacking (very useful!)
x, y = coordinates
name, age, job = person
print(f"x={x}, y={y}")
print(f"name={name}, age={age}, job={job}")

# Tuples are immutable
# coordinates[0] = 15  # This would raise an error!


# 3. SETS (like HashSet in Java)
# -------------------------------
print("\n3. Sets (Unique, Unordered):")

fruits = {"apple", "banana", "cherry"}
numbers_set = {1, 2, 3, 3, 3}  # Duplicates removed automatically

print(f"Fruits: {fruits}")
print(f"Numbers (duplicates removed): {numbers_set}")

# Set operations
fruits.add("orange")
fruits.remove("banana")  # Raises error if not found
fruits.discard("grape")  # Doesn't raise error if not found

print(f"Modified fruits: {fruits}")

# Set math operations
set1 = {1, 2, 3, 4}
set2 = {3, 4, 5, 6}

print(f"\nSet1: {set1}")
print(f"Set2: {set2}")
print(f"Union: {set1 | set2}")
print(f"Intersection: {set1 & set2}")
print(f"Difference: {set1 - set2}")
print(f"Symmetric difference: {set1 ^ set2}")


# 4. DICTIONARIES (like HashMap in Java)
# ---------------------------------------
print("\n4. Dictionaries (Key-Value Pairs):")

# Creating dictionaries
person_dict = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "skills": ["Python", "Java", "SQL"]
}

print(f"Person: {person_dict}")

# Accessing values
print(f"Name: {person_dict['name']}")
print(f"Age: {person_dict.get('age')}")  # Safer, returns None if not found
print(f"Country: {person_dict.get('country', 'USA')}")  # With default

# Modifying dictionaries
person_dict["age"] = 31
person_dict["email"] = "alice@example.com"
del person_dict["city"]

print(f"Modified: {person_dict}")

# Dictionary methods
print(f"\nKeys: {list(person_dict.keys())}")
print(f"Values: {list(person_dict.values())}")
print(f"Items: {list(person_dict.items())}")

# Iterating over dictionary
print("\nIterating:")
for key, value in person_dict.items():
    print(f"  {key}: {value}")


# 5. LIST COMPREHENSIONS (Powerful!)
# -----------------------------------
print("\n5. List Comprehensions:")

# Java way:
# List<Integer> squares = new ArrayList<>();
# for (int i = 0; i < 10; i++) {
#     squares.add(i * i);
# }

# Python way:
squares = [i * i for i in range(10)]
print(f"Squares: {squares}")

# With condition
evens = [i for i in range(20) if i % 2 == 0]
print(f"Even numbers: {evens}")

# More complex
words = ["hello", "world", "python", "java"]
uppercase = [word.upper() for word in words if len(word) > 4]
print(f"Long words uppercase: {uppercase}")

# Nested comprehension
matrix = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print(f"Multiplication table:\n{matrix}")


# 6. DICT AND SET COMPREHENSIONS
# -------------------------------
print("\n6. Dict and Set Comprehensions:")

# Dictionary comprehension
squares_dict = {i: i * i for i in range(1, 6)}
print(f"Squares dict: {squares_dict}")

# Set comprehension
unique_lengths = {len(word) for word in words}
print(f"Unique word lengths: {unique_lengths}")


# 7. COMMON PATTERNS
# ------------------
print("\n7. Common Patterns:")

# Enumerate (get index and value)
fruits_list = ["apple", "banana", "cherry"]
print("Enumerate:")
for index, fruit in enumerate(fruits_list):
    print(f"  {index}: {fruit}")

# Zip (combine multiple iterables)
names = ["Alice", "Bob", "Charlie"]
ages = [25, 30, 35]
cities = ["NY", "LA", "Chicago"]

print("\nZip:")
for name, age, city in zip(names, ages, cities):
    print(f"  {name} is {age} years old and lives in {city}")

# Creating dict from zip
person_data = dict(zip(names, ages))
print(f"\nDict from zip: {person_data}")

# Filter and map (functional style)
numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens_filtered = list(filter(lambda x: x % 2 == 0, numbers_list))
doubled = list(map(lambda x: x * 2, numbers_list))

print(f"\nFiltered evens: {evens_filtered}")
print(f"Doubled: {doubled}")


# EXERCISES
# ---------
print("\n" + "=" * 50)
print("EXERCISES")
print("=" * 50)

# Exercise 1: Create a list of numbers 1-20, then use list comprehension
# to create a new list with only numbers divisible by 3

# Exercise 2: Create a dictionary of students with their grades
# Use dict comprehension to create a new dict with only passing grades (>= 60)

# Exercise 3: Given two lists of equal length, create a dictionary
# where first list items are keys and second list items are values

# Exercise 4: Remove duplicates from a list while preserving order
# Hint: You can't use set() as it doesn't preserve order

print("\nUncomment and implement the exercises!")
print("Run this file with: python3 lesson_03_collections.py")
