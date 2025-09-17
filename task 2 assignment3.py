
import math

# 1. Ask the user for a number as input
try:
    number = float(input("Enter a positive number: "))

    if number <= 0:
        print("Please enter a number greater than 0.")
    else:
        # 2. Perform calculations using the math module
        sqrt_result = math.sqrt(number)
        log_result = math.log(number)
        sine_result = math.sin(number)

        # 3. Display the results
        print(f"\nResults for the number {number}:")
        print(f"Square root: {sqrt_result}")
        print(f"Natural logarithm (ln): {log_result}")
        print(f"Sine (in radians): {sine_result}")

except ValueError:
    print("Invalid input. Please enter a valid numeric value.")
