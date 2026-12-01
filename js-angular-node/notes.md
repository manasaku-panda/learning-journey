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