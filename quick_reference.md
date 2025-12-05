# Python Quick Reference for Java Developers

## Key Differences

| Concept | Java | Python |
|---------|------|--------|
| Variable declaration | `String name = "John";` | `name = "John"` |
| Constants | `final int MAX = 100;` | `MAX = 100` (convention: UPPERCASE) |
| Null | `null` | `None` |
| Boolean | `true`, `false` | `True`, `False` |
| This | `this` | `self` |
| New object | `new Person()` | `Person()` |
| Increment | `i++` | `i += 1` |
| String concat | `"Hello " + name` | `f"Hello {name}"` |
| Array/List | `int[] arr = {1,2,3}` | `arr = [1, 2, 3]` |
| HashMap | `Map<K,V> map = new HashMap<>()` | `map = {}` |
| Interface | `interface Flyable` | `from abc import ABC` |
| Package | `package com.example;` | Directory with `__init__.py` |
| Import | `import java.util.List;` | `from collections import List` |
| Main method | `public static void main(String[] args)` | `if __name__ == "__main__":` |

## Common Patterns

### Java → Python

```python
# Java: for (int i = 0; i < 10; i++)
for i in range(10):
    pass

# Java: for (String item : items)
for item in items:
    pass

# Java: items.stream().filter(x -> x > 5).collect(Collectors.toList())
filtered = [x for x in items if x > 5]

# Java: Optional<String>
from typing import Optional
def find_user(id: int) -> Optional[str]:
    return None

# Java: try-with-resources
with open("file.txt") as f:
    content = f.read()
```

## Quick Commands

```bash
# Run a Python file
python3 script.py

# Interactive Python shell
python3

# Install packages
pip install package-name

# List installed packages
pip list

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On macOS/Linux
```

## Useful Built-in Functions

- `len(obj)` - length of collection
- `range(n)` - generate sequence 0 to n-1
- `enumerate(list)` - get index and value
- `zip(list1, list2)` - combine lists
- `sorted(list)` - return sorted copy
- `sum(list)` - sum of numbers
- `max(list)`, `min(list)` - max/min value
- `any(list)`, `all(list)` - boolean checks
- `type(obj)` - get type
- `isinstance(obj, type)` - type check
- `dir(obj)` - list attributes/methods
- `help(obj)` - get documentation
