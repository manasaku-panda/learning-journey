# Python Tuples and Sets

## Tuples

A tuple is an ordered and immutable collection.

## Important characteristics:
1. Ordered: Elements maintain their positions.
2. Immutable: You cannot change existing elements.
3. Allows duplicates.
4. Supports indexing and slicing.

### Creating a Tuple

```python
skills = ("Python", "Node.js", "React")
```

### Accessing Elements

```python
print(skills[0])
```

Output:

```python
Python
```

### Immutability

```python
skills[0] = "Java"
```

Output:

```python
TypeError
```

### When to Use Tuples

- Coordinates
- Database configuration
- Fixed values
- Read-only data

---

## Sets

A set is an unordered collection of unique values.

## Important characteristics:
1. Stores unique values.
2. Does not support indexing.
3. Can be modified.
4. Useful for membership checking.
5. Elements must be hashable.

### Creating a Set

```python
skills = {"Python", "Node.js", "React"}
```

---

## Uniqueness

Sets automatically remove duplicates.

```python
skills = {"Python", "Python", "React"}

print(skills)
```

Output:

```python
{'Python', 'React'}
```

---

## Membership Testing

### List

```python
"Python" in skills
```

Time Complexity:

```text
O(n)
```

### Set

```python
"Python" in skills
```

Time Complexity:

```text
O(1)
```

### Why?

Sets use hash tables internally.

---

## Set Operations

### Union (`|`)

Returns all unique values.

```python
backend = {"Python", "Node.js"}

frontend = {"React", "Angular"}

print(backend | frontend)
```

Output:

```python
{'Python', 'Node.js', 'React', 'Angular'}
```

---

### Intersection (`&`)

Returns common values.

```python
skills1 = {"Python", "SQL", "Git"}

skills2 = {"Python", "Java", "Git"}

print(skills1 & skills2)
```

Output:

```python
{'Python', 'Git'}
```

---

### Difference (`-`)

Returns values present in the first set but not the second.

```python
skills1 = {"Python", "SQL", "Git"}

skills2 = {"Python", "Java"}

print(skills1 - skills2)
```

Output:

```python
{'SQL', 'Git'}
```

---

### Symmetric Difference (`^`)

Returns values unique to both sets.

```python
skills1 = {"Python", "SQL"}

skills2 = {"Python", "Java"}

print(skills1 ^ skills2)
```

Output:

```python
{'SQL', 'Java'}
```

---

## Important: remove() vs discard()

```python
skills = {"Node.js", "Python"}

skills.remove("AWS")    # KeyError
skills.discard("AWS")   # No error
```

- remove() raises an error if the element doesn't exist.
- discard() does nothing if the element doesn't exist.
---

## Quick Revision

### Tuple

```python
skills = ("Python", "React")
```

- Ordered
- Immutable

### Set

```python
skills = {"Python", "React"}
```

- Unordered
- Unique values only

### Membership

```python
"Python" in skills
```

### Set Operations

```python
set1 | set2   # Union

set1 & set2   # Intersection

set1 - set2   # Difference

set1 ^ set2   # Symmetric Difference
```

### Complexities

```text
List Membership -> O(n)

Set Membership -> O(1)
```

--- 