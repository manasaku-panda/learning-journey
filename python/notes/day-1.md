## Variables 
    A varibale is a name given to a memory location in a program.
## Data Types
    5 types of datatypes are availabe in py.
    Integer, String, Float, Boolean, None

## Keywords
    These are reserved words in python mean these are used while we wrote program and can not be used as an Identifier 
    Ex - and, as, if, else, except, finally, yield, for, from, elif, import.. **False** F must be capital

## Types of Operators
    An operator is a symbol that performs a certain operation between operands.
    Arithmetic Operators ( + , - ,*, / , % ,** )
    Relational / Comparison Operators ( == , != , > , < , >= , <= )
    Assignment Operators ( = , +=, -= ,*= , /= , %= ,**= )
    Logical Operators ( not , and , or )

## Type Casting
    the process of converting a value from one type to another it is also called **type conversion**

## Input in Python
    input() statement in python is used to accept values (using keyboard) from user
    input( ) #result for input( ) is always a **str**
    but we can parse/convert it to another type ex int(input()) 

# Strings
    String is data type that stores a sequence of characters.
    Basic Operation -- 
        concate - "hello" + "world"
        length of str - len("hello")
        Indexing
            str = "TESTS"
            str[0] = 'A' **Not Allowed** Because strings are immutable

        We can create a new string using methods like --
            text = "hello"
            new_text = text.replace("h","H")
            now new_text become "Hello" **new object in memory**
    
## Slicing
    Accessing parts of a string
    str[ starting_idx : ending_idx ] #ending idx is not included
    