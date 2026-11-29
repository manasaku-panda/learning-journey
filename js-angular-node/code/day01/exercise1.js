// Q1
console.log("Start");

setTimeout(() => {
  console.log("Timeout");
}, 0);

Promise.resolve().then(() => {
  console.log("Promise");
});

console.log("End");

/*
op - Start, End, Promise, Timeout


Promise callback is placed in the microtask queue and The event loop processes all microtasks before any timer callbacks.

Key Rule

Synchronous code
    ↓
Microtasks (Promises, queueMicrotask)
    ↓
Macrotasks (setTimeout, setInterval)
*/

// Q2 - 
console.log("Start");

setTimeout(() => {
  console.log("Async operation finished");
}, 0);

// Blocking loop
for (let i = 0; i < 5_000_000_000; i++) {
  // heavy work
}

console.log("Loop finished");

/*
 op - startTransition, Loop Finished, Async operation finished
 Even though the timer delay is 0 ms, JavaScript cannot execute the callback until the current synchronous task finishes. 

 */