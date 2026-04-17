name = "Python Programming "

print(name.upper())
print(name.lower())
print(name.title())
print(name.replace("P", "J"))
print(name.isupper())
print(name.islower())
print(name.isnumeric())
print(name.find("Pro"))
print("Pro" in name)
print("swift" not in name)

# Example 5 : ord() and chr()

# ord() returns the ASCII/Unicode integer code of a single character
# Use case: Checking character rankings or simple encryption
print(ord('A'))  # Output: 65

# chr() returns the character string represented by an ASCII number
# Use case: Generating alphabet lists dynamically
print(chr(65))  # Output: A

# Example 6: max() min() len()

# max() returns the character with the highest ASCII value
print(max("abc"))  # Output: c

# min() returns the character with the lowest ASCII value
print(min("abc"))  # Output: a

# len() returns the total count of characters in the string
# Use case: Verifying character limits in a form field.
print(len("welcome"))  # Output: 7

# Example 7: in , not in operators - returns True/False

s = "welcome"

# 'in' operator: Checks if the substring exists inside the main string
print("come" in s)  # True  (because 'come' is part of 'welcome')
print("lome" in s)  # False (because those exact letters aren't together)

# 'not in' operator: Checks if the substring DOES NOT exist
print("come" not in s)  # False (it says it's not there, but it actually is)
print("lome" not in s)  # True  (it says it's not there, and it's correct)

# Example 9 : Testing strings  True/False

s = "welcome to python"

# .isalnum() -> Checks if string is Alphanumeric (Letters + Numbers, No spaces/symbols)
print(s.isalnum())  # False (because of spaces)

# .isalpha() -> Checks if string contains ONLY letters
print("Welcome".isalpha())  # True

# .isdigit() -> Checks if string contains ONLY digits
# Great for verifying phone numbers or zip codes in forms!
print("2012".isdigit())  # True

# .isidentifier() -> Checks if string is a valid variable name
print("first Number".isidentifier())  # False (cannot have spaces)

# .islower() -> Checks if all characters are lowercase
print(s.islower())  # True

# .isupper() -> Checks if all characters are uppercase
print("WELCOME".isupper())  # True

# .isspace() -> Checks if string contains ONLY whitespace
# Perfect for checking if a required field was left empty!
print(" ".isspace())  # True

# Example 10 : Searching for Substrings

s = "welcome to python"

# .endswith() -> Checks if the string ends with a specific value
print(s.endswith("thon"))  # True

# .startswith() -> Checks if the string starts with a specific value
print(s.startswith("good"))  # False

# .find() -> Searches for a substring and returns the INDEX (position)
# If not found, it returns -1
print(s.find("come"))  # 3 (w=0, e=1, l=2, c=3)
print(s.find("become"))  # -1 (not found)

# .count() -> Returns the number of times a character/substring appears
print(s.count("t"))  # 2 (one in 'to', one in 'python')

# Example 11: Converting String

s = "String in PYTHON"

# .capitalize() -> Only the first letter of the whole string becomes capital
s1 = s.capitalize()
print(s1)  # Output: String in python

# .title() -> Every word starts with a capital letter
s2 = s.title()
print(s2)  # Output: String In Python

# .lower() -> All characters become lowercase
s3 = s.lower()
print(s3)  # Output: string in python

# .upper() -> All characters become uppercase
s4 = s.upper()
print(s4)  # Output: STRING IN PYTHON

# .swapcase() -> Flips cases (Lower becomes Upper, Upper becomes Lower)
s5 = s.swapcase()
print(s5)  # Output: sTRING IN python

# .replace() -> Replaces a specific word/character with another
s6 = s.replace("in", "on")
print(s6)  # Output: String on PYTHON

# Example 12: Reverse a string

# Method 1: Using a For Loop
# This is a good way to understand how strings are built manually.
s = "welcome"
rev_str = ""

for i in s:
    # Here is the trick: we put the new character BEFORE the existing rev_str
    rev_str = i + rev_str

print("reversed string is:", rev_str)  # Output: emoclew

# Method 2: Using Slicing (The Pythonic Way)
# Faster and much more common in real automation projects.
s = "welcome"
rev_str = s[::-1]  # Uses [start:stop:step] logic

print(rev_str)  # Output: emoclew
