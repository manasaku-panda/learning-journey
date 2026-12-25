## What is Event Loop?

Allows Node.js to handle asynchronous operations on a single JavaScript thread.

Node.js Event Loop is the mechanism that allows Node.js to perform non-blocking asynchronous operations even though JavaScript runs on a single thread. It continuously checks the Call Stack and various queues, and moves tasks to the Call Stack when it becomes empty. This enables Node.js to handle many operations concurrently without creating a new thread for every request.

---

## What is the difference between the Call Stack, Microtask Queue and Callback Queue?

### Call Stack
- The place where JavaScript executes functions.
- Only one task executes at a time.
- Follows LIFO (Last In, First Out).

### Microtask Queue
- Gets higher priority than the Callback Queue.
- Contains:
  - Promise.then()
  - Promise.catch()
  - Promise.finally()
  - queueMicrotask()

### Callback Queue (Macrotask Queue)
- Contains:
  - setTimeout()
  - setInterval()
  - I/O callbacks
  - Event callbacks

---

## Why does Promise execute before setTimeout?

Because microtasks are processed before macrotasks.

---

## What blocks the Event Loop?

CPU-intensive synchronous operations.

Examples:
- Large loops
- Complex calculations
- Image processing
- Video processing

---

## How to handle CPU-heavy tasks?

- Worker Threads
- Child Processes
- Background Jobs

---

## Most Important Rule

### Execution Order

```txt
Call Stack Empty
      ↓
Run all Microtasks
      ↓
Run one Macrotask
      ↓
Repeat
```

---

## What is the difference between process.nextTick() and Promise.then()?

### Answer

- process.nextTick() uses the nextTick queue.
- Promise.then() uses the microtask queue.
- process.nextTick() has higher priority than Promise.then().

### Notes

Priority Order:

```txt
Call Stack
↓
process.nextTick()
↓
Promise.then()
↓
setTimeout()
```

Example:

```js
console.log("A");

process.nextTick(() => {
  console.log("B");
});

Promise.resolve().then(() => {
  console.log("C");
});

console.log("D");
```

Output:

```txt
A
D
B
C
```

Reason:

```txt
nextTick > Promise
```

---

## What happens if an application continuously schedules microtasks while receiving thousands of HTTP requests?

### Answer

The application can suffer from microtask starvation.

If microtasks continuously add new microtasks, the Event Loop keeps processing them and delays timers, I/O operations, and incoming HTTP requests.

### Notes

Example:

```js
function runForever() {
  Promise.resolve().then(runForever);
}

runForever();
```

Event Loop:

```txt
Microtask
↓
Creates another Microtask
↓
Creates another Microtask
↓
Never ends
```

Effects:

- Delayed HTTP requests
- Delayed database responses
- Delayed timers
- High CPU usage
- Poor application performance

Interview Keyword:

```txt
Microtask Starvation
```

## Difference between map() and forEach()?

### Answer

- map() creates and returns a new array.
- forEach() executes a function for each element but does not return a new array.

### Notes

#### map()

```js
const nums = [1, 2, 3];

const doubled = nums.map(num => num * 2);
```

Result:

```js
[2, 4, 6]
```

#### forEach()

```js
nums.forEach(num => {
  console.log(num);
});
```

Returns:

```js
undefined
```

Use:
- map() → Transformation
- forEach() → Side effects

---

## Difference between filter() and find()?

### Answer

- filter() returns all matching elements.
- find() returns the first matching element.

### Notes

```js
const nums = [1, 2, 3, 4, 5];
```

#### filter()

```js
nums.filter(num => num > 3);
```

Result:

```js
[4, 5]
```

#### find()

```js
nums.find(num => num > 3);
```

Result:

```js
4
```

---

## What is the purpose of the initial value in reduce()?

### Answer

The initial value specifies the starting value of the accumulator.

### Notes

```js
const nums = [1, 2, 3];

nums.reduce((acc, curr) => {
  return acc + curr;
}, 0);
```

Here:

```txt
acc starts with 0
```

Without an initial value:

```txt
First array element becomes acc
```

---

## Do map() and filter() modify the original array?

### Answer

No.

Both methods return a new array and do not modify the original array.

### Notes

```js
const nums = [1, 2, 3];

const doubled = nums.map(num => num * 2);
```

Original:

```js
[1, 2, 3]
```

Result:

```js
[2, 4, 6]
```

---

## Scenario: You need to process 100,000 records and calculate grouped statistics. How would you choose between these methods, and what performance considerations matter?

### Answer

- Use map() for data transformation.
- Use filter() for filtering records.
- Use reduce() for aggregation and grouping.
- Prefer a single reduce() or loop when performance is critical to avoid creating unnecessary intermediate arrays.

### Notes

Example:

```js
const stats = records.reduce((acc, item) => {
  // grouping logic
  return acc;
}, {});
```

Performance Considerations:

- Multiple map/filter chains create intermediate arrays.
- reduce() can perform multiple operations in one pass.
- Fewer iterations generally improve performance for large datasets.

---

## Most Important Rules

### Returns

```txt
map()       → New Array
forEach()   → undefined
filter()    → New Array
find()      → First Match
reduce()    → Single Value
```

### Modifies Original Array?

```txt
map()      → No
filter()   → No
find()     → No
reduce()   → No
```

### Interview Rule

```txt
map()    → Transform Data

filter() → Select Data

find()   → Find One Item

reduce() → Aggregate Data
```

# JavaScript Set and Map

## Q1. What is the difference between Set and Map in JavaScript?

### Answer

- `Set` stores unique values.
- `Map` stores key-value pairs with unique keys.
- Both preserve insertion order during iteration.

### Notes

```js
const ids = new Set([1, 2, 2]); // Unique values: 1, 2
const jobs = new Map([[1, "Developer"]]); // Key 1 -> Developer
```

---

## Q2. Can a Map have an object as a key?

### Answer

Yes. A `Map` supports keys of any type, including objects. Object keys are compared by reference.

### Notes

```js
const user = { id: 1 };
const map = new Map();
map.set(user, "Manasa");
console.log(map.get(user)); // Manasa
console.log(map.get({ id: 1 })); // undefined (different object)
```

---

## Q3. What happens when you add the same value twice to a Set?

### Answer

A duplicate value is ignored. The Set contains only one occurrence of that value.

### Notes

```js
const values = new Set();
values.add(10);
values.add(10);
console.log(values.size); // 1
```

Two distinct objects with identical properties are not duplicates because objects are compared by reference.

---

## Q4. How is Map different from a normal JavaScript object?

### Answer

- `Map` accepts keys of any type; object property keys are strings or symbols.
- `Map` has a `size` property and is directly iterable.
- A normal object is often suitable for records with known property names.

### Notes

```js
const map = new Map();
map.set(101, "Job A");
console.log(map.get(101));

const object = { title: "Job A" };
console.log(object.title);
```

---

## Q5. Scenario: Your application processes thousands of job records, and you need to avoid processing duplicate job IDs. How would you implement this efficiently?

### Answer

Use a `Set` to track processed job IDs. Before processing each record, check `has(id)`. Skip IDs already present; otherwise add the ID and process the job. Set membership checks are efficient on average.

### Notes

```js
const seenIds = new Set();

for (const job of jobs) {
  if (seenIds.has(job.id)) continue;
  seenIds.add(job.id);
  console.log("Processing", job.id);
}
```

This deduplicates within one in-memory run. For multiple workers or restarts, use persistent deduplication such as a database unique constraint.

---

## Most Important Rules

- `Set` = unique values.
- `Map` = key-value pairs.
- Objects are compared by reference in Sets and as Map keys.
- Use `Set.has()` to check if an ID was seen.
- Use `Map.get()` to retrieve a value by key.