📘 Assignment 3: Module 4 – Functions & Modules in Python
✅ Task 1: Calculate Factorial Using a Function
🔹 Problem Statement:

Write a Python program that:

Defines a function named factorial that takes a number as an argument and calculates its factorial using a loop or recursion.

Returns the calculated factorial.

Calls the function with a sample number and prints the output.

🧠 Concept:

A factorial of a number n (written as n!) is the product of all positive integers less than or equal to n.

Example:
5! = 5 × 4 × 3 × 2 × 1 = 120

🧾 Sample Code (Using Loop):
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Sample call
number = 5
print(f"The factorial of {number} is {factorial(number)}")

✅ Expected Output:
The factorial of 5 is 120

✅ Task 2: Using the Math Module for Calculations
🔹 Problem Statement:

Write a Python program that:

Asks the user for a number as input.

Uses the math module to calculate:

Square root of the number

Natural logarithm (log base e) of the number

Sine of the number (in radians)

Displays the calculated results.

🧠 Concept:

To use mathematical functions in Python, we import the math module.

Functions:

math.sqrt(x) – square root

math.log(x) – natural log (base e)

math.sin(x) – sine function (input in radians)

🧾 Sample Code:
import math

# Ask user for a number
num = float(input("Enter a number: "))

# Calculate using math module
square_root = math.sqrt(num)
natural_log = math.log(num)
sine_value = math.sin(num)

# Display results
print(f"Square root of {num} is: {square_root}")
print(f"Natural log of {num} is: {natural_log}")
print(f"Sine of {num} radians is: {sine_value}")

⚠️ Note:

The number entered must be positive for the square root and logarithm functions to work.

✅ Expected Output:
Enter a number: 25
Square root of 25 is: 5.0
Natural log of 25 is: 3.2188758248682006
Sine of 25 radians is: -0.13235175009777303
