## difference between * and ** 
Multiplication (3 * 2 → 6) but Exponentiation / Power (3 ** 2 → 9)
Repeats strings/lists ("hi" * 2 → "hihi") but not applicable in **

Mutable - (can modify)
Immutable (cannot modify)

**Feature**	        **List ([])**	    **Tuple (())**	    **Set (set() / {})**	                **Dictionary ({k: v})**
**Mutability**	    Mutable 	        Immutable 	        Mutable (elements must be immutable)	Mutable (keys must be immutable)
**Ordering**	    Ordered	            Ordered	            Unordered	                            Ordered (insertion order in Python 3.7+)
**Duplicates**	    Allowed	            Allowed	            Not allowed	                            Keys: No / Values: Yes
**Indexing**	    Yes(0-based)        Yes(0-based)	    No	                                    By Key
**Lookup Time**     O(n)	            O(n)	            O(1) average (Hash table)	            O(1) average (Hash table)

**JavaScript**	                            **Python**
let age = 25	                            age = 25
typeof age	                                type(age)
console.log()	                            print()
prompt()	                                input()
Number(value)	                            int(value) / float(value)
null	                                    None