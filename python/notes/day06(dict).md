# Python Dictionaries

## 1. What is a Dictionary?

A dictionary is a mutable collection of key-value pairs.

### Example

```python
job = {
    "title": "Python Developer",
    "company": "Google",
    "salary": 80000
}
```

### Characteristics

- Stores key-value pairs.
- Mutable.
- Keys are unique.
- Keys must be hashable.
- Values can be any Python object.
- Maintains insertion order (Python 3.7+).

---

## 2. Accessing Dictionary Values

### Using `[]`

```python
print(job["title"])
```

Output:

```text
Python Developer
```

### Using `get()`

```python
print(job.get("salary"))
```

Output:

```text
80000
```

### Missing Key

```python
job["location"]
```

Raises:

```text
KeyError
```

### Safe Access

```python
job.get("location", "Remote")
```

Returns:

```text
Remote
```

---

## 3. Dictionary Methods

### `keys()`

Returns dictionary keys.

```python
job.keys()
```

### `values()`

Returns dictionary values.

```python
job.values()
```

### `items()`

Returns key-value pairs.

```python
job.items()
```

### `update()`

Adds or updates key-value pairs.

```python
job.update({"salary": 100000})
```

### `pop()`

Removes a key and returns its value.

```python
job.pop("salary")
```

### `clear()`

Removes all dictionary entries.

```python
job.clear()
```

---

## 4. Adding and Updating Values

### Adding

```python
job["location"] = "Bangalore"
```

### Updating

```python
job["salary"] = 120000
```

### Deleting

```python
del job["location"]
```

---

## 5. Nested Dictionaries

A nested dictionary contains another dictionary.

```python
job = {
    "title": "Python Developer",
    "company": {
        "name": "Google",
        "location": "Bangalore"
    }
}
```

### Access Nested Values

```python
print(job["company"]["name"])
```

Output:

```text
Google
```

### Update Nested Values

```python
job["company"]["location"] = "Hyderabad"
```

---

## 6. Dictionary Iteration

### Iterate Through Keys

```python
for key in job:
    print(key)
```

### Iterate Through Values

```python
for value in job.values():
    print(value)
```

### Iterate Through Keys and Values

```python
for key, value in job.items():
    print(key, value)
```

---

## 7. Dictionary Comprehension

Creates dictionaries using a concise expression.

### Syntax

```python
{key: value for item in iterable}
```

### Example

```python
numbers = [1, 2, 3]

squares = {
    num: num * num
    for num in numbers
}

print(squares)
```

Output:

```python
{1: 1, 2: 4, 3: 9}
```

---
