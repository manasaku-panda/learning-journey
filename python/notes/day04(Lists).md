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