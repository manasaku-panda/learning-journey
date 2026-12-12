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