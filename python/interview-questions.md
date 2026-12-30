# Python Interview Notes

## 1. Why do lists over-allocate memory, and how do tuples differ?

- Lists use dynamic arrays and over-allocate extra capacity to make `.append()` O(1) amortized.
- Tuples allocate the exact fixed size needed, making them lighter and more memory-efficient.

---

## 2. What is the time complexity of `list.pop(0)` vs `list.pop()`?

- `pop()` is **O(1)** because it removes the last element.
- `pop(0)` is **O(n)** because all remaining elements must shift left in memory.
- For frequent left-pops, use `collections.deque`.

---

## 3. What is the difference between `copy.copy()` and `copy.deepcopy()` on a list of lists?

### Shallow Copy

- Creates a new outer list.
- Inner lists are still referenced.

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.copy(a)

b[0].append(5)

print(a)
```

Output:

```python
[[1, 2, 5], [3, 4]]
```

### Deep Copy

- Recursively copies all nested objects.
- Changes in one object do not affect the other.

```python
import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)
```

---

## 4. `is` vs `==`

### `==`

Compares values.

```python
a = [1, 2]
b = [1, 2]

print(a == b)
```

Output:

```python
True
```

### `is`

Compares object identity (memory location).

```python
print(a is b)
```

Output:

```python
False
```

### Best Practice

```python
if value is None:
    pass
```

Use `is None` when checking for `None`.

---

## 5. What is Dynamic Typing in Python?

Dynamic typing means you do not need to declare a variable's data type explicitly.

Python determines the type automatically at runtime.

```python
x = 10
x = "Python"
x = True
```

---

## 6. Difference Between Type Conversion and Type Casting

### Type Conversion (Implicit Conversion)

- Automatic conversion by Python.
- Also called Implicit Conversion.

```python
a = 5
b = 2.5

print(a + b)
```

Output:

```python
7.5
```

### Type Casting (Explicit Conversion)

- Performed manually by the programmer.
- Also called Explicit Conversion.

```python
num = "100"

num = int(num)
```

---

## 7. What is Short-Circuit Evaluation?

Python stops evaluating conditions as soon as the final result is known.

### Example with `and`

```python
False and print("Hello")
```

Output:

```python
False
```

The second condition is never executed.

### Example with `or`

```python
True or print("Hello")
```

Output:

```python
True
```

The second condition is skipped because Python already knows the result.

---

## 8. Difference Between `/` and `//`

### `/`

Performs normal division and always returns a float.

```python
10 / 3
```

Output:

```python
3.3333333333333335
```

### `//`

Performs floor division.

```python
10 // 3
```

Output:

```python
3
```

Rounds down to the nearest integer.

---

## 9. What is List Comprehension?

List comprehension is a concise way to create lists in Python by combining iteration and optional filtering into a single expression.

### Syntax

```python
[new_value for item in iterable]
```

### Example

```python
numbers = [1, 2, 3, 4, 5]

squares = [num * num for num in numbers]

print(squares)
```

Output:

```python
[1, 4, 9, 16, 25]
```

---

## 10. What Happens If a Dictionary Key Is Missing?

### Using `dict[key]`

```python
job = {
    "title": "Python Developer"
}

print(job["salary"])
```

Output:

```python
KeyError
```

### Using `dict.get()`

```python
print(job.get("salary"))
```

Output:

```python
None
```

### Default Value

```python
print(job.get("salary", 0))
```

Output:

```python
0
```

---

## 11. Scenario: If your job dataset grows to one million records, would you still filter everything in Python or move filtering to the database? Why?

For datasets containing millions of records, filtering should be performed in the database.

### Why?

- Databases use indexes.
- Databases use query optimizers.
- Less memory consumption.
- Faster execution.
- Reduced network traffic.

### Good Practice

```sql
SELECT *
FROM jobs
WHERE salary > 100000;
```

Instead of:

```python
# Fetch all records
# Then filter in Python
```

---

# Python Strings

## Q1: What is a String?

A string is a sequence of characters enclosed within:

- Single quotes (`' '`)
- Double quotes (`" "`)
- Triple quotes (`""" """`)

### Examples

```python
name = "Python"
city = 'Bhubaneswar'

message = """
Hello
World
"""
```

---

## Q2: Are Strings Mutable?

No.

Strings are immutable in Python.

### Invalid Example

```python
text = "Python"

text[0] = "J"
```

Output:

```python
TypeError
```

### Valid Approach

```python
text = "Python"

text = "J" + text[1:]
```

Output:

```python
Jython
```

---

## Q3: Difference Between `split()` and `join()`

### `split()`

Converts:

```text
String → List
```

Example:

```python
"Python,SQL".split(",")
```

Output:

```python
['Python', 'SQL']
```

### `join()`

Converts:

```text
List → String
```

Example:

```python
",".join(["Python", "SQL"])
```

Output:

```python
Python,SQL
```

---

## Q4: Difference Between `find()` and `index()`?

### `find()`

```python
text.find("Java")
```

Output:

```python
-1
```

Returns `-1` if not found.

### `index()`

```python
text.index("Java")
```

Output:

```python
ValueError
```

Raises an exception if not found.

---

## Difference Between Indexing and Slicing?

### Indexing

Used to access a single element.

```python
text = "Python"

print(text[0])
```

Output:

```python
P
```

### Slicing

Used to access a range of elements.

```python
text = "Python"

print(text[0:4])
```

Output:

```python
Pyth
```

### Key Difference

| Indexing | Slicing |
|-----------|-----------|
| Returns a single element | Returns multiple elements |
| Uses one index | Uses start and end indexes |
| Example: `text[2]` | Example: `text[2:5]` |

### Interview Answer

Indexing retrieves a single element using its position, whereas slicing retrieves a sequence of elements using a range of positions.

---

## What Does `text[::-1]` Do?

```python
text = "Python"

print(text[::-1])
```

Output:

```python
nohtyP
```

### Explanation

```python
string[start:end:step]
```

A step value of `-1` traverses the string backward.

### Example

```python
name = "Manasa"

print(name[::-1])
```

Output:

```python
asanaM
```

### Interview Answer

`text[::-1]` uses slicing with a step value of `-1` to reverse a string.

---

## Difference Between `strip()` and `replace()`?

### `strip()`

Removes characters from the beginning and end.

```python
text = "   Python   "

print(text.strip())
```

Output:

```python
Python
```

### Example

```python
text = "###Python###"

print(text.strip("#"))
```

Output:

```python
Python
```

### `replace()`

Replaces matching text anywhere in the string.

```python
text = "I love Java"

print(text.replace("Java", "Python"))
```

Output:

```python
I love Python
```

### Key Difference

| strip() | replace() |
|----------|----------|
| Removes characters | Replaces characters |
| Affects only start/end | Affects entire string |
| Mostly used for cleaning input | Mostly used for modifying text |

### Interview Answer

`strip()` removes characters from the beginning and end of a string, while `replace()` replaces matching text throughout the string.

---

## Scenario: You Receive Inconsistent User Input Containing Uppercase Letters, Spaces and Special Characters. How Would You Normalize It Before Storing It in a Database?

### Input

```text
"   MANASA@GMAIL.COM!!!   "
```

### Solution

```python
import re

email = "   MANASA@GMAIL.COM!!!   "

email = email.strip()
email = email.lower()
email = re.sub(r"[^a-zA-Z0-9@._]", "", email)

print(email)
```

Output:

```python
manasa@gmail.com
```

### Steps

1. Remove leading and trailing spaces.

```python
text.strip()
```

2. Convert to lowercase.

```python
text.lower()
```

3. Remove unwanted special characters.

```python
re.sub()
```

4. Validate the input.

5. Store the cleaned value in the database.

### Interview Answer

Before storing user input, remove leading and trailing spaces using `strip()`, convert text to lowercase using `lower()`, remove unwanted special characters, validate the format, and then store the normalized value in the database.

---
# Python Lists Interview Questions

---

## Q1: Difference Between Indexing and Slicing?

### Indexing

Returns a single element.

```python
skills[0]
```

Output:

```python
Python
```

### Slicing

Returns multiple elements.

```python
skills[0:2]
```

Output:

```python
['Python', 'Node.js']
```

### Interview Answer

Indexing returns a single element, whereas slicing returns a portion of the list.

---

## Q2: Difference Between append() and insert()?

### append()

Adds an element at the end.

```python
skills.append("React")
```

### insert()

Adds an element at a specific index.

```python
skills.insert(1, "React")
```

### Interview Answer

`append()` always adds at the end and is generally O(1), while `insert()` adds at a specified position and may require shifting elements, making it O(n).

---

## Q3: Difference Between remove() and pop()?

### remove()

Removes by value.

```python
skills.remove("React")
```

### pop()

Removes by index and returns the element.

```python
item = skills.pop()
```

### Interview Answer

`remove()` deletes an element by value, while `pop()` deletes an element by index and returns the removed value.

---

## Q4: What is the Time Complexity of pop() vs pop(0)?

### pop()

```python
skills.pop()
```

Time Complexity:

```text
O(1)
```

### pop(0)

```python
skills.pop(0)
```

Time Complexity:

```text
O(n)
```

### Reason

All remaining elements must shift left.

### Interview Answer

`pop()` is O(1), while `pop(0)` is O(n) because elements need to be shifted after removal.

---

## Q1: Difference Between a Python List and Tuple?

### List

Lists are mutable.

```python
skills = ["Python", "Node.js"]

skills.append("React")
```

Output:

```python
['Python', 'Node.js', 'React']
```

### Tuple

Tuples are immutable.

```python
skills = ("Python", "Node.js")

skills[0] = "React"
```

Output:

```python
TypeError
```

### Comparison

| List | Tuple |
|--------|--------|
| Mutable | Immutable |
| Uses `[]` | Uses `()` |
| More memory | Less memory |
| More flexible | Slightly faster |

### Interview Answer

Lists are mutable collections, while tuples are immutable. Tuples are generally more memory-efficient and suitable for fixed data.

---

## Q2: Difference Between `append()` and `insert()`?

### `append()`

Adds an item at the end.

```python
skills = ["Python", "Node.js"]

skills.append("React")
```

Output:

```python
['Python', 'Node.js', 'React']
```

### `insert()`

Adds an item at a specific index.

```python
skills = ["Python", "React"]

skills.insert(1, "Node.js")
```

Output:

```python
['Python', 'Node.js', 'React']
```

### Complexity

```text
append() -> O(1)
insert() -> O(n)
```

### Interview Answer

`append()` adds an item to the end of a list, whereas `insert()` adds an item at a specific position and may require shifting existing elements.

---

## Q3: Difference Between `remove()` and `pop()`?

### `remove()`

Removes by value.

```python
skills = ["Python", "Node.js", "React"]

skills.remove("Node.js")
```

Output:

```python
['Python', 'React']
```

### `pop()`

Removes by index and returns the removed value.

```python
skills = ["Python", "Node.js", "React"]

item = skills.pop(1)

print(item)
```

Output:

```python
Node.js
```

### Interview Answer

`remove()` deletes an item by value, while `pop()` deletes an item by index and returns the removed element.

---

## Q4: What Happens When You Access an Invalid List Index?

```python
skills = ["Python", "Node.js"]

print(skills[5])
```

Output:

```python
IndexError: list index out of range
```

### Safe Approach

```python
if len(skills) > 5:
    print(skills[5])
```

### Interview Answer

Accessing an invalid index raises an `IndexError` because the requested position does not exist in the list.

---

## Q5: Scenario: Your Application Stores Thousands of Tracked Jobs. How Would You Handle Frequent Insertions and Deletions Efficiently?

### Problem

```python
jobs.insert(0, job)
jobs.pop(0)
```

Complexity:

```text
O(n)
```

because elements need to shift.

### Better Approach

```python
from collections import deque

jobs = deque()
```

### Efficient Operations

```python
jobs.appendleft(job)
jobs.popleft()
```

Complexity:

```text
O(1)
```

### Large Scale Systems

For very large datasets:

- PostgreSQL
- MySQL
- MongoDB

Use database indexes and filtering instead of keeping everything in memory.

### Interview Answer

For frequent insertions and deletions at the beginning of a collection, I would use `collections.deque` because it provides O(1) operations. For large datasets, I would store the records in a database and rely on indexing for performance.

---

# Python Sets and Tuple Interview Questions

---

## Q1: Difference Between a Python List and Tuple?

### List

```python
skills = ["Python", "Node.js"]
```

- Mutable
- Uses `[]`

### Tuple

```python
skills = ("Python", "Node.js")
```

- Immutable
- Uses `()`

### Interview Answer

Lists are mutable collections, while tuples are immutable. Tuples are generally more memory-efficient and slightly faster.

---

## Q2: Why Are Tuples Faster Than Lists?

### Reason

Lists maintain extra memory for future growth.

Tuples allocate only the required memory because their size cannot change.

### Interview Answer

Tuples are faster because they are immutable and require less memory management than lists.

---

## Q3: What Makes Sets Different From Lists?

### List

```python
["Python", "Python", "React"]
```

Duplicates allowed.

### Set

```python
{"Python", "Python", "React"}
```

Output:

```python
{'Python', 'React'}
```

Duplicates removed.

### Interview Answer

Sets store unique values only, while lists allow duplicates and preserve insertion order.

---

## Q4: Why Is Membership Testing Faster In a Set?

### List

```python
"Python" in skills
```

Complexity:

```text
O(n)
```

### Set

```python
"Python" in skills
```

Complexity:

```text
O(1)
```

### Interview Answer

Sets use hash tables internally, allowing average O(1) lookups compared to O(n) for lists.

---

## Q5: Difference Between Union and Intersection?

### Union

Returns all unique elements.

```python
set1 | set2
```

### Intersection

Returns common elements.

```python
set1 & set2
```

### Interview Answer

Union combines all unique values from both sets, whereas intersection returns only the common values.

---

## Q6: Scenario: How Would You Find Matching Skills Between a Candidate and a Job?

```python
job_skills = {"Python", "SQL", "Git"}

candidate_skills = {"Python", "React", "Git"}

matching = job_skills & candidate_skills

print(matching)
```

Output:

```python
{'Python', 'Git'}
```

### Interview Answer

I would use set intersection (`&`) to efficiently find common skills between the candidate and job requirements.

---

# Python Dictionary Interview Questions

---

## Q1: What is a Dictionary in Python?

A dictionary stores data as key-value pairs.

```python
job = {
    "title": "Python Developer",
    "salary": 80000
}
```

### Interview Answer

A dictionary is a mutable collection of key-value pairs that provides efficient lookup using hashable keys.

---

## Q2: Difference Between a List and Dictionary?

### List

```python
skills = ["Python", "SQL"]
```

- Accessed using indexes.
- Ordered collection.
- Allows duplicate values.

### Dictionary

```python
job = {
    "title": "Python Developer"
}
```

- Accessed using keys.
- Stores key-value pairs.
- Keys must be unique.

### Interview Answer

Lists store elements accessed by position, whereas dictionaries store values accessed using unique keys.

---

## Q3: Difference Between `dict[key]` and `dict.get(key)`?

### `dict[key]`

```python
job["salary"]
```

Raises `KeyError` if the key is missing.

### `dict.get()`

```python
job.get("salary")
```

Returns `None` if the key is missing.

### Default Value

```python
job.get("salary", 0)
```

Returns `0` if the key is missing.

### Interview Answer

`dict[key]` raises a `KeyError` for missing keys, while `get()` returns a default value without raising an exception.

---

## Q4: Can Dictionary Keys Be Duplicated?

No.

### Example

```python
job = {
    "salary": 80000,
    "salary": 100000
}

print(job)
```

Output:

```python
{'salary': 100000}
```

### Interview Answer

Dictionary keys must be unique. If the same key appears multiple times, the later value overwrites the earlier value.

---

## Q5: Can We Use a List as a Dictionary Key?

No.

### Invalid Example

```python
job = {
    ["Python", "SQL"]: "Backend Developer"
}
```

Raises:

```text
TypeError: unhashable type: 'list'
```

### Valid Example

```python
job = {
    ("Python", "SQL"): "Backend Developer"
}
```

### Interview Answer

Dictionary keys must be hashable. Lists are mutable and unhashable, while tuples containing only hashable elements can be used as keys.

---

## Q6: What is a Nested Dictionary?

A dictionary containing another dictionary.

### Example

```python
job = {
    "company": {
        "name": "Google",
        "location": "Bangalore"
    }
}
```

### Access

```python
print(job["company"]["name"])
```

Output:

```text
Google
```

### Interview Answer

Nested dictionaries represent hierarchical or structured data and are commonly used when processing JSON-like data.

---

## Q7: How Do You Iterate Through a Dictionary?

### Keys

```python
for key in job:
    print(key)
```

### Values

```python
for value in job.values():
    print(value)
```

### Key-Value Pairs

```python
for key, value in job.items():
    print(key, value)
```

### Interview Answer

We can iterate through dictionary keys directly, values using `values()`, and key-value pairs using `items()`.

---

## Q8: What is the Time Complexity of Dictionary Lookup?

### Example

```python
job["title"]
```

Average Time Complexity:

```text
O(1)
```

Worst Case:

```text
O(n)
```

### Why?

Python dictionaries use hash tables internally.

### Interview Answer

Dictionary lookup is O(1) on average because dictionaries use hash tables, although worst-case performance can be O(n).

---

## Q9: Difference Between `pop()` and `del`?

### `pop()`

```python
salary = job.pop("salary")
```

Removes the key and returns its value.

### `del`

```python
del job["salary"]
```

Removes the key without returning its value.

### Interview Answer

`pop()` removes a key and returns its associated value, whereas `del` removes the entry without returning the value.

---

## Q10: Scenario: How Would You Find a Job Using Its ID Efficiently?

### List Approach

```python
jobs = [
    {"id": 1, "title": "Python Developer"},
    {"id": 2, "title": "Node.js Developer"}
]

for job in jobs:
    if job["id"] == 2:
        print(job)
```

Time Complexity:

```text
O(n)
```

### Dictionary Approach

```python
jobs = {
    1: {"title": "Python Developer"},
    2: {"title": "Node.js Developer"}
}

print(jobs.get(2))
```

Average Lookup Complexity:

```text
O(1)
```

### Interview Answer

If frequent lookups by job ID are required, I would store jobs in a dictionary using the job ID as the key. This provides average O(1) lookup instead of searching a list in O(n).

---

# Quick Revision

## Creating Dictionary

```python
job = {
    "title": "Python Developer"
}
```

## Accessing

```python
job["title"]
job.get("title")
```

## Adding and Updating

```python
job["salary"] = 80000
```

## Removing

```python
job.pop("salary")
del job["title"]
```

## Methods

```python
job.keys()
job.values()
job.items()
job.update()
job.clear()
```

## Iteration

```python
for key, value in job.items():
    print(key, value)
```

## Nested Dictionary

```python
job["company"]["name"]
```

## Dictionary Comprehension

```python
{x: x*x for x in range(5)}
```

## Time Complexity

| Operation | Average Complexity |
|-----------|-------------------|
| Lookup | O(1) |
| Insert | O(1) |
| Update | O(1) |
| Delete by key | O(1) |
| Iteration | O(n) |

---

## Key Interview Points

- Dictionaries store key-value pairs.
- Keys must be unique and hashable.
- Dictionaries are mutable.
- `get()` handles missing keys safely.
- `items()` returns key-value pairs.
- Nested dictionaries represent structured data.
- Dictionary lookups are O(1) on average.
- Dictionary comprehension creates dictionaries concisely.
- Dictionaries preserve insertion order in Python 3.7+.

---