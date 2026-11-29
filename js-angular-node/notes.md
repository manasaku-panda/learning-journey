## Node.js event loop: Sync vs Async
    Node.js executes JavaScript using a single main JavaScript thread. The event loop allows Node.js to handle asynchronous operations without blocking the main thread while waiting for I/O operations.
    EX - 
        console.log("A");

        setTimeout(() => {
        console.log("B");
        }, 0);

        console.log("C");

      **  OP - A C B**

Concepts -  
    Call Stack executes synchronous JavaScript.
    Callback Queue holds eligible callbacks.
    Event Loop coordinates execution.
    Microtasks include Promise callbacks.

