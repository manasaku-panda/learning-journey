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


7. **What is short-circuit evaluation?**
   * Python stops evaluating conditions as soon as the final result is known. if first condition is failed it will not check second in **and** case
  
8. **Difference Between / and //**
   * / performs normal division and returns a float, whereas // performs floor division and returns the quotient rounded **down** to the nearest integer.
  
9. **What is List Comprehension?**
    * List comprehension is a concise way to create lists in Python by combining iteration and optional filtering into a single expression.
    * EX - 
      * numbers = [1, 2, 3, 4, 5]
      * squares = [num * num for num in numbers]
      * print(squares)
    * Output - [1, 4, 9, 16, 25]
    * Syntax - [new_value for item in iterable]
  
10. **What Happens If a Dictionary Key Is Missing?**
    * Accessing a missing key using dict[key] raises a KeyError. Using dict.get(key) safely returns None or a specified default value.
  
11. **Scenario: If your job dataset grows to one million records, would you still filter everything in Python or move filtering to the database? Why?**
    * For a dataset containing millions of records, filtering should be performed in the database rather than in Python. Databases are optimized for searching and filtering through indexes and query optimizers, reducing memory usage, network traffic, and execution time.
