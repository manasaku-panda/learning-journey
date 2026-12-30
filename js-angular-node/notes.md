## What is Event Loop?

The Event Loop is a mechanism that allows Node.js to perform asynchronous and non-blocking operations.

It continuously checks:
- Call Stack
- Microtask Queue
- Callback Queue

and executes tasks when the Call Stack becomes empty.

---

## Call Stack

- Executes synchronous code.
- Works one function at a time.
- Follows LIFO (Last In First Out).

Example:

```js
console.log("A");
console.log("B");
```

Output:

```txt
A
B
```

---

## Microtask Queue

Contains:

```js
Promise.then()
Promise.catch()
Promise.finally()
queueMicrotask()
```

Example:

```js
Promise.resolve().then(() => {
  console.log("Promise");
});
```

---

## Macrotask Queue (Callback Queue)

Contains:

```js
setTimeout()
setInterval()
I/O callbacks
setImmediate()
```

Example:

```js
setTimeout(() => {
  console.log("Timer");
}, 0);
```

---

## Execution Priority

```txt
Call Stack
    ↓
process.nextTick()
    ↓
Microtasks (Promises)
    ↓
Macrotasks (Timers, I/O)
```

Remember:

```txt
nextTick > Promise > setTimeout
```

---

## Promise vs setTimeout

```js
console.log("A");

setTimeout(() => {
  console.log("B");
}, 0);

Promise.resolve().then(() => {
  console.log("C");
});

console.log("D");
```

Output:

```txt
A
D
C
B
```

Reason:
- Synchronous code first
- Microtasks second
- Macrotasks last

---

## Nested Microtasks

```js
Promise.resolve().then(() => {
  console.log("1");

  Promise.resolve().then(() => {
    console.log("2");
  });
});
```

Output:

```txt
1
2
```

Node.js empties the entire microtask queue before moving to macrotasks.

---

# Event Loop Phases

```txt
Timers
  ↓
Pending Callbacks
  ↓
Idle / Prepare
  ↓
Poll
  ↓
Check
  ↓
Close Callbacks
```

---

## Timers Phase

Handles:

```js
setTimeout()
setInterval()
```

---

## Poll Phase

Handles:

- File operations
- Database responses
- Network requests
- Incoming requests

Example:

```js
fs.readFile(...)
```

---

## Check Phase

Handles:

```js
setImmediate()
```

---

## Close Callbacks

Handles:

```js
socket.on("close")
```

---

# setTimeout vs setImmediate

## setTimeout
- Runs in Timers phase
- Executes after timer delay

## setImmediate
- Runs in Check phase
- Executes after Poll phase

```js
setTimeout(() => {
  console.log("timeout");
}, 0);

setImmediate(() => {
  console.log("immediate");
});
```

### Interview Rule

```text
Main File:
Order not guaranteed

Inside I/O Callback:
setImmediate executes first
```

From the main file:

```txt
Order is not guaranteed.
```

Inside an I/O callback:

```js
fs.readFile(__filename, () => {
  setTimeout(() => console.log("timeout"), 0);

  setImmediate(() => {
    console.log("immediate");
  });
});
```

Output:

```txt
immediate
timeout
```

---

# Blocking the Event Loop

Bad:

```js
for(let i = 0; i < 10000000000; i++) {
}
```

Effect:

- Blocks server
- Delays requests
- Delays timers
- Poor performance

---

# 1000 Concurrent Requests Scenario

If one request performs CPU-heavy work:

```txt
Request 1 -> Heavy calculation
Request 2 -> Waiting
Request 3 -> Waiting
...
Request 1000 -> Waiting
```

Reason:

Node.js executes JavaScript on a single thread.

---

# JavaScript Scope, Hoisting and Closures

---

## What is Scope?

### Answer

Scope determines where a variable can be accessed in a program.

JavaScript provides:
- Global Scope
- Function Scope
- Block Scope

### Notes

#### Global Scope

Variables declared outside any function or block are globally accessible.

```js
let name = "Manasa";

function show() {
  console.log(name);
}
```

#### Function Scope

Variables declared inside a function can only be accessed within that function.

```js
function test() {
  let age = 25;
}

console.log(age); // Error
```

#### Block Scope

Variables declared with `let` and `const` are accessible only inside the block where they are declared.

```js
if (true) {
  let a = 10;
  const b = 20;
}
```

Outside the block:

```js
console.log(a); // Error
console.log(b); // Error
```

---

## Difference between var, let and const?

### Answer

| Feature | var | let | const |
|----------|-----|------|------|
| Scope | Function Scope | Block Scope | Block Scope |
| Re-declaration | ✅ Allowed | ❌ Not Allowed | ❌ Not Allowed |
| Re-assignment | ✅ Allowed | ✅ Allowed | ❌ Not Allowed |
| Hoisted | ✅ Yes | ✅ Yes | ✅ Yes |
| TDZ | ❌ No | ✅ Yes | ✅ Yes |

### Notes

#### var

```js
var name = "Manasa";

var name = "John";
```

- Function scoped
- Can be redeclared
- Hoisted and initialized with `undefined`

#### let

```js
let count = 1;

count = 2;
```

- Block scoped
- Cannot be redeclared in the same scope
- Can be reassigned

#### const

```js
const PI = 3.14;
```

- Block scoped
- Cannot be redeclared
- Cannot be reassigned

---

## What is Hoisting?

### Answer

Hoisting is JavaScript's behavior of moving declarations to the top of their scope before execution.

### Notes

#### var Hoisting

```js
console.log(a);

var a = 10;
```

Internally:

```js
var a;

console.log(a);

a = 10;
```

---

#### Function Hoisting

```js
sayHello();

function sayHello() {
  console.log("Hello");
}
```

Function declarations are fully hoisted.

---

#### let and const Hoisting

`let` and `const` are hoisted but cannot be accessed before initialization.

Attempting to do so results in a ReferenceError due to the Temporal Dead Zone (TDZ).

---

## What is the Temporal Dead Zone (TDZ)?

### Answer

The Temporal Dead Zone (TDZ) is the time between a variable's hoisting and initialization during which the variable cannot be accessed.

### Notes

```js
console.log(name);

let name = "Manasa";
```

Output:

```txt
ReferenceError
```

Reason:

```txt
Variable Hoisted
      ↓
Not Initialized
      ↓
Access Attempt
      ↓
ReferenceError
```

---

## What is a Closure?

### Answer

A closure is created when an inner function remembers and accesses variables from its outer function even after the outer function has finished executing.

### Notes

```js
function outer() {
  let count = 0;

  return function () {
    count++;
    console.log(count);
  };
}

const increment = outer();
```

The inner function keeps access to:

```js
count
```

even after `outer()` has completed execution.

---

## Where are Closures Used?

### Answer

Closures are commonly used for:

- Data privacy
- Counters
- Function factories
- Callbacks
- Event handlers
- Module pattern

### Notes

```js
function counter() {
  let count = 0;

  return {
    increment() {
      count++;
      return count;
    },

    decrement() {
      count--;
      return count;
    }
  };
}
```

The variable `count` remains private.

---

## Scenario: Two asynchronous callbacks use a loop variable. How can incorrect scoping cause unexpected output?

### Answer

Using `var` in a loop creates a single shared variable for all iterations. By the time asynchronous callbacks execute, the loop has completed and every callback accesses the same final value.

### Notes

Problem:

```js
for (var i = 0; i < 3; i++) {
  setTimeout(() => {
    console.log(i);
  }, 0);
}
```

All callbacks share the same `i`.

Solution:

```js
for (let i = 0; i < 3; i++) {
  setTimeout(() => {
    console.log(i);
  }, 0);
}
```

`let` creates a new binding for each iteration.

---

## Most Important Rules

### Scope

```txt
var   → Function Scope
let   → Block Scope
const → Block Scope
```

### Hoisting

```txt
var   → Hoisted + initialized as undefined

let   → Hoisted + TDZ

const → Hoisted + TDZ
```

### Closures

```txt
Inner Function
      ↓
Remembers
      ↓
Outer Variables
```

### Loop + Async

```txt
var → Shared Variable

let → New Variable Per Iteration
```

# JavaScript Array Methods

---

## What is an Array?

### Answer

An array is an ordered collection of values stored in a single variable.

### Notes

```js
const fruits = ["Apple", "Mango", "Orange"];
```

Access elements using an index.

```js
console.log(fruits[0]);
```

Array indexes start from:

```txt
0
```

---

## What is the difference between push() and pop()?

### Answer

- push() adds element(s) to the end of an array.
- pop() removes the last element from an array.

### Notes

```js
const arr = [1, 2];

arr.push(3);
```

Result:

```js
[1, 2, 3]
```

```js
arr.pop();
```

Result:

```js
[1, 2]
```

---

## What is the difference between shift() and unshift()?

### Answer

- unshift() adds element(s) to the beginning of an array.
- shift() removes the first element from an array.

### Notes

```js
const arr = [2, 3];

arr.unshift(1);
```

Result:

```js
[1, 2, 3]
```

```js
arr.shift();
```

Result:

```js
[2, 3]
```

---

## What is the difference between slice() and splice()?

### Answer

- slice() returns a portion of an array without modifying the original array.
- splice() modifies the original array.

### Notes

#### slice()

```js
const arr = [1, 2, 3, 4];

const result = arr.slice(1, 3);
```

Result:

```js
[2, 3]
```

Original array remains unchanged.

#### splice()

```js
const arr = [1, 2, 3, 4];

arr.splice(1, 2);
```

Result:

```js
[1, 4]
```

Original array is modified.

---

## What is map()?

### Answer

map() creates a new array by transforming every element of an existing array.

### Notes

```js
const nums = [1, 2, 3];

const doubled = nums.map(num => num * 2);
```

Result:

```js
[2, 4, 6]
```

---

## What is filter()?

### Answer

filter() creates a new array containing elements that satisfy a condition.

### Notes

```js
const nums = [1, 2, 3, 4, 5];

const even = nums.filter(num => num % 2 === 0);
```

Result:

```js
[2, 4]
```

---

## What is find()?

### Answer

find() returns the first element that matches a condition.

### Notes

```js
const nums = [1, 2, 3, 4];

const result = nums.find(num => num > 2);
```

Result:

```js
3
```

Returns:

```txt
First matching element
```

---

## What is findIndex()?

### Answer

findIndex() returns the index of the first matching element.

### Notes

```js
const nums = [10, 20, 30];

const index = nums.findIndex(num => num === 20);
```

Result:

```js
1
```

---

## What is forEach()?

### Answer

forEach() executes a function for each array element.

### Notes

```js
const nums = [1, 2, 3];

nums.forEach(num => {
  console.log(num);
});
```

Used for:
- Logging
- Updates
- Side effects

Does not return a new array.

---

## What is reduce()?

### Answer

reduce() combines all array elements into a single value.

### Notes

```js
const nums = [1, 2, 3, 4];

const sum = nums.reduce((acc, curr) => {
  return acc + curr;
}, 0);
```

Result:

```js
10
```

Where:

```txt
acc  = accumulator
curr = current value
```

---

## What is includes()?

### Answer

includes() checks whether an array contains a specified value.

### Notes

```js
const fruits = ["Apple", "Mango"];

fruits.includes("Apple");
```

Result:

```js
true
```

---

## What is some()?

### Answer

some() returns true if at least one element satisfies a condition.

### Notes

```js
const nums = [1, 3, 5, 8];

const result = nums.some(num => num % 2 === 0);
```

Result:

```js
true
```

---

## What is every()?

### Answer

every() returns true only if all elements satisfy a condition.

### Notes

```js
const nums = [2, 4, 6];

const result = nums.every(num => num % 2 === 0);
```

Result:

```js
true
```

---

## What is sort()?

### Answer

sort() sorts array elements.

### Notes

```js
const nums = [3, 1, 2];

nums.sort();
```

For numeric sorting:

```js
nums.sort((a, b) => a - b);
```

Ascending order.

---

## What is join()?

### Answer

join() converts an array into a string.

### Notes

```js
const arr = ["Node", "JS"];

const result = arr.join("-");
```

Result:

```txt
Node-JS
```

---

## What is split()?

### Answer

split() converts a string into an array.

### Notes

```js
const text = "Node-JS";

const result = text.split("-");
```

Result:

```js
["Node", "JS"]
```

---

## Most Important Rules

### Array Modification Methods

```txt
push()
pop()
shift()
unshift()
splice()
sort()
```

### Non-Modifying Methods

```txt
slice()
map()
filter()
find()
findIndex()
reduce()
some()
every()
includes()
```

### Returns

```txt
map()       → New Array
filter()    → New Array
find()      → Element
findIndex() → Index
reduce()    → Single Value
forEach()   → undefined
```

### Interview Rule

```txt
slice()  → Copy

splice() → Modify
```

# JavaScript Set and Map

## What is a Set?

### Answer

A `Set` stores **unique values**. Duplicate values are ignored, and iteration preserves insertion order.

### Notes

```js
const skills = new Set(["Node.js", "Angular", "Node.js"]);
console.log([...skills]); // ["Node.js", "Angular"]
```

Common operations:

- `add(value)` adds a value.
- `has(value)` checks for a value.
- `delete(value)` removes a value and returns a boolean.
- `clear()` removes everything.
- `size` gives the number of unique values (a property, not a method).

```js
const ids = new Set([1, 2]);
ids.add(3);
console.log(ids.has(2)); // true
console.log(ids.size);   // 3
ids.delete(1);
```

---

## What is a Map?

### Answer

A `Map` stores **key-value pairs**. Each key is unique, keys can be of any type, and iteration preserves insertion order.

### Notes

```js
const jobs = new Map();
jobs.set(101, "Backend Developer");
jobs.set(102, "Frontend Developer");
console.log(jobs.get(101)); // Backend Developer
```

Common operations:

- `set(key, value)` adds or updates an entry.
- `get(key)` retrieves a value, or `undefined` if the key is missing.
- `has(key)` checks whether a key exists.
- `delete(key)` removes an entry.
- `clear()` removes all entries.
- `size` gives the number of entries.

```js
for (const [id, title] of jobs) {
  console.log(id, title);
}
```

---

## What is the difference between Set and Map?

### Answer

- `Set` stores unique **values**.
- `Map` stores **key-value pairs** with unique keys.

### Notes

Use a `Set` for unique skills or visited IDs. Use a `Map` to associate job IDs with job details or group records by company.

---

## What is the difference between Map and Object?

### Answer

A `Map` allows keys of any type and has built-in `size` and convenient iteration. Object property keys are strings or symbols.

### Notes

```js
const key = { id: 1 };
const m = new Map();
m.set(key, "saved");
console.log(m.get(key)); // saved
```

---

## Do Sets remove duplicate objects?

### Answer

A `Set` compares objects by **reference**, not by their contents. Two separate objects with the same fields are still distinct values.

### Notes

```js
const a = { id: 1 };
const b = { id: 1 };
console.log(new Set([a, b]).size); // 2
```

For deduplicating records by `id`, track the ID in a `Set`, rather than inserting whole objects.

---

## Most Important Rules

- `Set` = unique values; `Map` = key-value pairs.
- Both preserve insertion order during iteration.
- `size` is a property; arrays use `length`.
- Object values/keys are compared by reference.
- A `Map` key can be a number, string, object, or other JavaScript value.
- Set and Map are often useful for membership checks and grouping; choose based on your data structure.

# Request/Response Lifecycle and Express Middleware Chain

## What is the Request/Response Lifecycle?

### Answer

It is the sequence from an HTTP request arriving at a server to the server sending its HTTP response.

### Notes

1. Client sends an HTTP request.
2. Node.js receives it.
3. Express runs matching middleware and routes.
4. Application logic may read data or call services.
5. A response is sent to the client.

---

## What is Express Middleware?

### Answer

Middleware is a function with access to `req`, `res`, and `next`. It can process the request, modify data, send a response, or pass control onward.

### Notes

```js
app.use((req, res, next) => {
  console.log(req.method, req.path);
  next();
});
```

- `req`: incoming request
- `res`: outgoing response
- `next()`: continue to the next matching middleware

---

## What happens if next() is not called?

### Answer

If middleware neither sends a response nor calls `next()`, the request remains pending.

### Notes

```js
app.use((req, res, next) => {
  console.log('Started');
  // Missing next() or response
});
```

---

## How does the Middleware Chain work?

### Answer

Express runs matching middleware and route handlers in their registration order. `next()` passes control to the next one.

### Notes

```js
app.use((req, res, next) => {
  console.log('First');
  next();
});

app.use((req, res, next) => {
  console.log('Second');
  next();
});

app.get('/jobs', (req, res) => {
  res.json({ message: 'Success' });
});
```

---

## What are the types of Express Middleware?

### Answer

1. Application-level
2. Router-level
3. Built-in
4. Third-party
5. Error-handling

### Notes

- `app.use()` registers application middleware.
- `router.use()` registers router middleware.
- `express.json()` parses JSON request bodies.
- Third-party packages can add middleware.
- Error middleware uses `(err, req, res, next)`.

---

## What is the difference between next() and next(err)?

### Answer

- `next()` passes control to the next matching middleware.
- `next(err)` passes an error to Express error-handling middleware.

### Notes

```js
app.get('/jobs', (req, res, next) => {
  next(new Error('Database unavailable'));
});

app.use((err, req, res, next) => {
  console.error(err);
  res.status(500).json({ message: 'Internal Server Error' });
});
```

In Express 5, rejected Promises returned by route handlers or middleware are automatically forwarded to error handling.

---

## Scenario: What happens if authentication middleware rejects a request?

### Answer

It can send an HTTP 401 response and stop the normal middleware chain. Later route handlers do not execute for that request.

### Notes

```js
function authenticate(req, res, next) {
  if (!req.headers.authorization) {
    return res.status(401).json({ message: 'Unauthorized' });
  }
  next();
}
```

This only checks for the presence of a header; real authentication must validate credentials or tokens.

---

## Most Important Rules

- Middleware order matters.
- `next()` continues; `res.send()` and `res.json()` send responses.
- Do not leave a request without a response or `next()`.
- Register error-handling middleware after routes.
- Use authentication and validation middleware before protected route logic.

