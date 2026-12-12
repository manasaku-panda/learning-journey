# Python Strings

## What is a String?

A string is a sequence of characters used to represent text data.

```python
name = "Manasa"
city = 'Bhubaneswar'
```

---

## Creating Strings

### Single Quotes

```python
name = 'Python'
```

### Double Quotes

```python
name = "Python"
```

### Triple Quotes

Used for multi-line strings.

```python
message = """
Hello
Welcome to Python
"""
```

---

## String Indexing

Each character has a position called an index.

```python
text = "Python"
```

```text
P  y  t  h  o  n
0  1  2  3  4  5
```

### Access Characters

```python
print(text[0])
```

Output:

```text
P
```

---

## Negative Indexing

```text
P  y  t  h  o  n
-6 -5 -4 -3 -2 -1
```

```python
print(text[-1])
```

Output:

```text
n
```

---

## String Slicing

Syntax:

```python
string[start:end]
```

Example:

```python
text = "Python"

print(text[0:4])
```

Output:

```text
Pyth
```

### More Examples

```python
print(text[:3])
```

Output:

```text
Pyt
```

```python
print(text[2:])
```

Output:

```text
thon
```

---

## String Methods

### upper()

Converts to uppercase.

```python
print("python".upper())
```

Output:

```text
PYTHON
```

---

### lower()

Converts to lowercase.

```python
print("PYTHON".lower())
```

Output:

```text
python
```

---

### capitalize()

Capitalizes only the first letter.

```python
print("python".capitalize())
```

Output:

```text
Python
```

---

### title()

Capitalizes the first letter of every word.

```python
print("python developer".title())
```

Output:

```text
Python Developer
```

---

### strip()

Removes leading and trailing spaces.

```python
text = "   Python   "

print(text.strip())
```

Output:

```text
Python
```

---

### replace()

Replaces a value with another value.

```python
text = "I love Java"

print(text.replace("Java", "Python"))
```

Output:

```text
I love Python
```

---

### split()

Converts string to list.

```python
skills = "Python,SQL,React"

print(skills.split(","))
```

Output:

```python
['Python', 'SQL', 'React']
```

---

### join()

Converts list to string.

```python
skills = ["Python", "SQL", "React"]

print(", ".join(skills))
```

Output:

```text
Python, SQL, React
```

---

## Searching in Strings

### find()

Returns index if found.

```python
text = "Python Developer"

print(text.find("Developer"))
```

Output:

```text
7
```

Returns:

- Index value if found
- -1 if not found

---

### in Operator

Checks if a substring exists.

```python
print("Python" in "Python Developer")
```

Output:

```text
True
```

---

## String Formatting

### f-string

Recommended approach.

```python
name = "Manasa"
skill = "Python"

print(f"{name} knows {skill}")
```

Output:

```text
Manasa knows Python
```

---

## String Immutability

Strings are immutable.

❌ Not Allowed

```python
text = "Python"

text[0] = "J"
```

Error:

```text
TypeError
```

✅ Correct Approach

```python
text = "Python"

text = "J" + text[1:]

print(text)
```

Output:

```text
Jython
```
---

### reverse()

Reverse a string.

```python
strs = "THIS IS A STRING"

strrev = strs[::-1]
print(strrev)
```

Output:

```text
GNIRTS A SI SIHT
```

---
## Quick Revision

```python
text.upper()
text.lower()
text.strip()
text.replace()
text.split()
",".join(list)

text.find()
text.count()

text.startswith()
text.endswith()

"Python" in text

text[::-1]
```

---

## Key Points

✅ Strings are immutable

✅ Support indexing and slicing

✅ split() converts String → List

✅ join() converts List → String

✅ strip() removes leading/trailing spaces

✅ f-strings are preferred for formatting

✅ "Python" in text checks existence of a substring