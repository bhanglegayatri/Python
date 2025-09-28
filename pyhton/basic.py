import os
import json
import datetime
from collections import defaultdict, Counter
import random


# 1. BASIC DATA TYPES AND VARIABLES

print("=" * 60)
print("1. BASIC DATA TYPES AND VARIABLES")
print("=" * 60)

int_num = 42
float_num = 3.14159
complex_num = 3 + 4j

single_quote = 'Hello, Sir'
double_quote = "Good morning"
multiline_String = """This shows a 
multiline string"""
f_string  = f"Integer: {int_num}, Float: {float_num: .2f}"

is_python_awesome = True
is_boring  = False

empty_value = None

print(f"Integer: {int_num} (type: {type(int_num).__name__})")
print(f"Float: {float_num} (type: {type(float_num).__name__})")
print(f"Complex: {complex_num} (type: {type(complex_num).__name__})")
print(f"F-String: {f_string}")
print(f"Boolean: {is_python_awesome}")
print(f"Empty Value: {empty_value}, type: {type(empty_value).__name__}")

#2. OPERATORS

print("*" * 60)
print("2. OPERATORS")
print("=" * 60)

a, b = 6, 3

#Arithmetic Operators
print(f"Addition: {a} + {b} = {a+b}")
print(f"Subtraction: {a} - {b} =  {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Modulus Disivion: {a} % {b} = {a % b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Power: {a} ** {b} = {a ** b}")

# Comparison Operators
print("\nComparion operators")
print(f"Equal: {a} == {b} is {a == b}")
print(f"Not equal: {a} != {b} is {a != b}")
print(f"Less than or euqual: {a} <= {b} is  {a <= b}")
print(f"Greater than or equal {a} >= {b}: is {a >= b}")

#Logical operators
print("\nLogical operators")
print(f"True and False = {False and False}")
print(f"True or False = {True or False}")
print(f"not true = {not a > b}")

# 3. DATA STUCTURES
print()
print("*" * 60)
print("3. DATA STRUCTURE")
print("*" * 60)

#Lists
fruits = ["apple", "banana", "cherry"]
numbers = [1, 2, 3, 4, 5, 6]
mixed_list = [1, "hello", 3.14, True]

print()
print("-"*10,"1. lists".upper(), "-"*10)
print(f"Original list: {fruits}")
print(f"Mixed list: {mixed_list}")
fruits.append("orange")
fruits.insert(1, "grape")
fruits.remove("banana")
print(f"Modified list: {fruits}")
print(f"List sclicing [1:3]: {fruits[1:3]}")
print(f"List comprehensive (squares): {[x**2 for x in numbers if x % 2 == 0]}")

# Tuples (immutable)

print()
print("-"*10,"2. tuples".upper(), "-"*10)
coordinates = (10, 20)
colors = ("red", "green", "blue", "voilet")
print(f"Tuple: {coordinates}, accessing first element: {coordinates[0]}")

# Dictonaries
print()
print("-"*10,"3. dictionaries".upper(), "-"*10)
student = {
    "name": "Alice Groove",
    "age": 21,
    "grades": [88, 92, 79],
    "is_enrolled": True
}

print(f"Dictionary: {student}")
print(f"Name: {student['name']}")
print(f"Age: {student.get("age", "Unknown")}")
student["major"] = "Computer Science"
print(f"Updated Dictionary: {student}")

print(f"Ditcionary comprehension")
square_numbers = {x: x** 2 for x in range(1, 6)}
print(f"Square numbers: {square_numbers}")
