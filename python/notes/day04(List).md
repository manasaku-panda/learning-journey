# Python Lists

## What is a List?

A list is an ordered, mutable collection that can store multiple values.

### Example

```python
skills = ["Python", "Node.js", "React", "SQL"]
```

### Characteristics

- Ordered
- Mutable
- Allows duplicates
- Supports indexing and slicing

---

## Indexing

Used to access a single element.

```python
skills = ["Python", "Node.js", "React"]

print(skills[0])
```

Output:

```python
Python
```

### Negative Indexing

```python
print(skills[-1])
```

Output:

```python
React
```

---

## Slicing

Used to extract multiple elements.

```python
skills = ["Python", "Node.js", "React", "SQL"]

print(skills[1:3])
```

Output:

```python
['Node.js', 'React']
```

### Note

```python
[start:end]
```

End index is excluded.

---

## append()

Adds an item at the end of the list.

```python
skills = ["Python", "Node.js"]

skills.append("React")

print(skills)
```

Output:

```python
['Python', 'Node.js', 'React']
```

### Time Complexity

```text
O(1) Amortized
```

---

## insert()

Adds an item at a specific position.

```python
skills = ["Python", "React"]

skills.insert(1, "Node.js")

print(skills)
```

Output:

```python
['Python', 'Node.js', 'React']
```

### Time Complexity

```text
O(n)
```

---

## remove()

Removes an item by value.

```python
skills = ["Python", "Node.js", "React"]

skills.remove("Node.js")

print(skills)
```

Output:

```python
['Python', 'React']
```

### Important

```python
skills.remove("Java")
```

Output:

```python
ValueError
```

if item does not exist.

---

## pop()

Removes and returns an item.

### Remove Last Item

```python
skills = ["Python", "Node.js", "React"]

item = skills.pop()

print(item)
```

Output:

```python
React
```

### Remove Item by Index

```python
item = skills.pop(1)
```

Output:

```python
Node.js
```

### Time Complexity

```text
pop()   -> O(1)
pop(0)  -> O(n)
```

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

## Quick Revision

```python
skills[0]         # Indexing

skills[1:3]       # Slicing

skills.append()   # Add at end

skills.insert()   # Add at index

skills.remove()   # Remove by value

skills.pop()      # Remove by index
```

### Time Complexities

```text
append()   -> O(1)
insert()   -> O(n)
remove()   -> O(n)
pop()      -> O(1)
pop(0)     -> O(n)
```

### Interview One-Liners

- Lists are ordered and mutable.
- Indexing returns one element.
- Slicing returns multiple elements.
- append() is generally faster than insert().
- remove() removes by value.
- pop() removes by index and returns the removed element.
- Avoid pop(0) for frequent queue operations.