1. **Why do lists over-allocate memory, and how do tuples differ?**
	* Lists use dynamic arrays and over-allocate extra capacity to make .append() O(1) amortized. Tuples allocate the exact fixed size needed, making them lighter and cached by Python for small sizes.

2. **What is the time complexity of list.pop(0) vs list.pop()?**
	* pop() is O(1), while pop(0) is O(n) because all remaining elements shift left in memory. For frequent left-pops, use collections.deque.

3. **What is the difference between copy.copy() and copy.deepcopy() on a list of lists?**
	* Shallow copy (copy.copy() or [:]) creates a new outer list but copies references to the inner lists; mutating an inner list affects both. Deep copy recursively duplicates all nested objects.

4. **`is` vs `==`?**
    *  `==` compares values; `is` compares identity (same object in memory). Use `is None` for None checks.

5. **What is Dynamic Typing in Python?**
    * Dynamic typing means you do not need to declare a variable's data type explicitly. Python determines the type automatically at runtime.
  
6. **Difference Between Type Conversion and Type Casting ?**
   * Type Conversion - Automatic conversion by Python and is also called Implicit Conversion
   * Type Casting - Explicit conversion by programmer and is also called Explicit Conversion


