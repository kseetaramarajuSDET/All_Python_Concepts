
print(round(30.33432432))
print(abs(-3432432))


# ------------------------------------------------------------------
# PYTHON MATH MODULE - COMPLETE PRACTICE GUIDE
# Purpose: Mastering numerical logic for Web & API Automation
# ------------------------------------------------------------------

import math

# 1. ROUNDING METHODS (Crucial for UI Price/Coordinate Validation)
# ------------------------------------------------------------------

num = 15.62

# math.ceil() -> Rounds UP to the nearest integer
# Use case: If a user buys 1.2 GB of data, they are billed for 2 GB.
print(f"Ceiling of {num}: {math.ceil(num)}")  # Output: 16

# math.floor() -> Rounds DOWN to the nearest integer
# Use case: Calculating how many full items a user can afford.
print(f"Floor of {num}: {math.floor(num)}")    # Output: 15

# math.trunc() -> Simply cuts off the decimal (Trunk-ate)
# Use case: Stripping decimals without rounding logic.
print(f"Truncated {num}: {math.trunc(num)}")  # Output: 15


# 2. POWER AND SQUARE ROOT (Useful for Data Science/Complex Testing)
# ------------------------------------------------------------------

# math.sqrt() -> Returns the square root as a float
print(f"Square root of 64: {math.sqrt(64)}")   # Output: 8.0

# math.pow(x, y) -> x raised to the power of y
# Note: Always returns a float.
print(f"2 power 3: {math.pow(2, 3)}")          # Output: 8.0


# 3. ABSOLUTE AND FACTORIAL
# ------------------------------------------------------------------

# math.fabs() -> Returns the Absolute value (converts negative to positive)
# Use case: Calculating the distance between two web elements.
negative_val = -50
print(f"Absolute value: {math.fabs(negative_val)}") # Output: 50.0

# math.factorial() -> Returns x! (x * x-1 * x-2...)
print(f"Factorial of 5: {math.factorial(5)}")       # Output: 120 (5*4*3*2*1)


# 4. MATHEMATICAL CONSTANTS
# ------------------------------------------------------------------

# No brackets needed for these as they are constants, not functions.
print(f"Value of Pi: {math.pi}")  # Output: 3.141592653589793
print(f"Value of e: {math.e}")    # Output: 2.718281828459045


# 5. SPECIAL AUTOMATION METHODS (Remainder & GCD)
# ------------------------------------------------------------------

# math.remainder(x, y) -> Returns the remainder after division
# Use case: Checking if a number of items fits perfectly into rows.
print(f"Remainder of 10/3: {math.remainder(10, 3)}") # Output: 1.0

# math.gcd() -> Greatest Common Divisor
print(f"GCD of 12 and 18: {math.gcd(12, 18)}")       # Output: 6


# ------------------------------------------------------------------
# PRACTICE TIP:
# In Automation, use 'math.ceil' when you need to click a
# "Next Page" button if there are any leftover items (e.g., 11 items,
# 10 per page = 2 pages).
# ------------------------------------------------------------------