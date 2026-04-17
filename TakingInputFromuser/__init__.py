# in python any thing u take from user will be considered as string


# We use input() to get data from user, and int() to convert that string to a number
num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

# Checking the data type to verify the conversion worked
print(type(num1))  # Output: <class 'int'>
print(type(num2))  # Output: <class 'int'>

# Performing mathematical addition instead of string concatenation
print(num1 + num2)  # Example: If inputs are 100 and 200, Output will be 300

# Approach 2: Taking input and converting to integer at the same time

# We use input() to get data from user, and int() to convert that string to a number
num3 = int(input("Enter first number: "))
num4 = int(input("Enter second number: "))

# Checking the data type to verify the conversion worked
print(type(num3))  # Output: <class 'int'>
print(type(num4))  # Output: <class 'int'>

# Performing mathematical addition instead of string concatenation
print(num3 + num4)  # Example: If inputs are 100 and 200, Output will be 300
