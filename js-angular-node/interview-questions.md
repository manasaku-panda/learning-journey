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