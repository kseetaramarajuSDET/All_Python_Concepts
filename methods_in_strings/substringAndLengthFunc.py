# Slicing Operator
# We define a variable 'name' and assign it a string value.
# Python indexes start at 0 (from the left) and -1 (from the right).
name = "python programming"

# len() calculates the total number of characters, including the space.
# "python" (6) + " " (1) + "programming" (11) = 18
print(len(name))  # Output: 18

# Positive Indexing: Accesses the character at position 0 (the very first one).
print(name[0])  # Output: p

# Negative Indexing: Accesses the last character of the string.
print(name[-1])  # Output: g

# Accesses the character at index 3 (remember: 0=p, 1=y, 2=t, 3=h).
print(name[3])  # Output: h

# Slicing [start:end]: Starts at index 0 and goes UP TO, but DOES NOT include index 3.
# It captures indices 0, 1, and 2.
print(name[0:3])  # Output: pyt

# Slicing [:]: Omitting both numbers means "start at the beginning and go to the end."
# This creates a full copy of the string.
print(name[:])  # Output: python programming

# Slicing [0:]: Starts at index 0 and goes all the way to the end.
# Since 0 is the start, this also prints the full string.
print(name[0:])  # Output: python programming

# Slicing [:3]: Omitting the first number defaults the start to 0.
# This is a shortcut for [0:3]. It takes everything from the start up to index 3.
substring = name[:3]
print(substring)  # Output: pyt


