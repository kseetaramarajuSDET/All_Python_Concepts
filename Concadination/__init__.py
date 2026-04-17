# Concatenation +

# 1. Numeric Operations (Addition)
print(10 + 10)      # 20 valid
print(10.5 + 12.0)  # 22.5 valid
print(10 + 10.5)    # 20.5 valid

# 2. String Concatenation
print('welcome' + 'python') # welcomepython

# 3. Boolean Arithmetic (In Python, True=1 and False=0)
print(True + 5)     # 6 valid
print(False + 5)    # 5 valid
print(True + True)  # 2 valid

# 4. INVALID Operations (TypeErrors)
# These will throw errors because Python cannot mix Numbers/Booleans with Strings using '+'
# print(10 + 'welcome')     # Not valid bcoz 2 values are different type
# print(10.5 + 'welcome')   # Not valid bcoz 2 values are different type
# print(True + 'welcome')   # Not valid bcoz 2 values are different type