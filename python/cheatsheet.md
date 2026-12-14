## Difference Between `*` and `**`
* **Math:** `*` performs multiplication (`3 * 2` → `6`), whereas `**` performs exponentiation / power (`3 ** 2` → `9`).
* **Sequences:** `*` repeats strings or lists (`"hi" * 2` → `"hihi"`), whereas `**` is not applicable to sequences (raises a `TypeError`).

---

## Mutability Overview
* **Mutable:** Can be modified in place after creation.
* **Immutable:** Cannot be modified in place after creation.

### Data Structures Comparison

| Feature | List (`[]`) | Tuple (`()`) | Set (`set()` / `{}`) | Dictionary (`{k: v}`) |
| :--- | :--- | :--- | :--- | :--- |
| **Mutability** | Mutable | Immutable | Mutable *(elements must be immutable)* | Mutable *(keys must be immutable)* |
| **Ordering** | Ordered | Ordered | Unordered | Ordered *(insertion order in Python 3.7+)* |
| **Duplicates** | Allowed | Allowed | Not allowed | Keys: No / Values: Yes |
| **Indexing** | Yes (0-based) | Yes (0-based) | No | By Key |
| **Lookup Time** | $O(n)$ | $O(n)$ | $O(1)$ average *(Hash table)* | $O(1)$ average *(Hash table)* |

---

## JavaScript vs. Python Quick Reference

| JavaScript | Python |
| :--- | :--- |
| `let age = 25` | `age = 25` |
| `typeof age` | `type(age)` |
| `console.log()` | `print()` |
| `prompt()` | `input()` |
| `Number(value)` | `int(value) / float(value)` |
| `null` | `None` |
| `&&` | `and` |
| `||` | `or` |
| `!value` | `not value` |
| `===` | `==` |
| `includes()` | `in` |
| `else if` | `elif` |
| `arr.push(x)` |	`arr.append(x)` |
| `arr.splice(i, 0, x)` |	`arr.insert(i, x)` |
| `arr.splice(i, 1)` |	`arr.pop(i)` |
| `arr.splice(arr.indexOf(x), 1)` |	`arr.remove(x)` |
| `arr.slice(0, 2)` |	`arr[0:2]` |
| `arr.length` |	`len(arr)` |