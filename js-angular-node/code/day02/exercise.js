// Q1 - Muliple Promises what will be the output
/*console.log("1");

Promise.resolve().then(() => {
  console.log("2");
});

Promise.resolve().then(() => {
  console.log("3");
});

console.log("4");*/

// op - 1 4 2 3 ::-- Explanation - Both Promise callbacks are added to the Microtask Queue and are executed in the order they were queued (FIFO).

// Q2 - Nested Microtasks
/*console.log("1");

Promise.resolve().then(() => {
  console.log("2");

  Promise.resolve().then(() => {
    console.log("3");
  });
});

console.log("4");*/

// OP - 1 4 2 3 ::-- Explanation - Same both microtasks after first microtask execution it will create next one and next one execute

// Q3 - process.nextTick vs Promise
/*console.log("A");

process.nextTick(() => {
  console.log("B");
});

Promise.resolve().then(() => {
  console.log("C");
});

console.log("D");*/

// OP - A D B C :: - Explanation - process.nextTick() callbacks are executed before Promise microtasks because the nextTick queue has higher priority than the Microtask Queue.

// Q4 - nextTick Inside Promise
/*Promise.resolve().then(() => {
  console.log("1");

  process.nextTick(() => {
    console.log("2");
  });
});

console.log("3");*/

// OP - 3 1 2 ::- Explanation - The Promise callback executes first because it is already in the Microtask Queue. During its execution, it schedules a process.nextTick() callback. Once the Promise callback finishes, Node.js processes the newly added nextTick callback.

// Q5 - Promise vs Timer
/*setTimeout(() => {
  console.log("A");
}, 0);

Promise.resolve().then(() => {
  console.log("B");
});

console.log("C");*/

// OP - C B A :: - Explanation - microtask has more priority than marcotask so it will execute first.

// Q6 - setImmediate vs setTimeout
/*setTimeout(() => {
  console.log("timeout");
}, 0);

setImmediate(() => {
  console.log("immediate");
});*/

// OP - timeout immediate ::- Explanation - When scheduled from the main module, the execution order between setTimeout(fn, 0) and setImmediate(fn) is not guaranteed and depends on the event loop timing. 


// Q7 - All Queues
console.log("Start");

process.nextTick(() => {
  console.log("nextTick");
});

Promise.resolve().then(() => {
  console.log("promise");
});

setTimeout(() => {
  console.log("timeout");
}, 0);

setImmediate(() => {
  console.log("immediate");
});

console.log("End");

// OP - Start End nextTick Promise timeout immediate 