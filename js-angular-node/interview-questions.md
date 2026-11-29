1. What is the Node.js event loop?
    Node js Event Loop is the mechanism that allow Node.js to perform non-blocking asynchronous operations even though Javascript runs on single thread. it contineously check the call stack and various queues and move task to callstack when it's empty. this enables Node.js to handel many operations concurrently without creating a thread for every request.
2. What is the difference between the Call Stack, Microtask Queue and Callback Queue?
    Call Stack - The place where JavaScript executes functions, Only one task executes at a time. 
    Microtask Queue - Gets higher priority than Callback Queue, contains Promises 
    Callback Queue (Macrotask Queue) - contains timers, I/O callbacks, Some event callbacks
    **Execution order**
        Call Stack Empty
                ↓
        Process ALL Microtasks
                ↓
        Process ONE Callback Queue Task
                ↓
        Again check Microtasks
3. Scenario: Your API handles 1,000 concurrent requests. One request performs a CPU-intensive operation. What happens to the other requests?
    A CPU-intensive request blocks the Node.js Event Loop because JavaScript executes on a single thread. While that task is running, other incoming requests cannot be processed and must wait, causing increased response times and reduced throughput. CPU-heavy work should be offloaded to Worker Threads or separate processes.