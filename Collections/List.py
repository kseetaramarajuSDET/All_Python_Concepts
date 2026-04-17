# In Python, a List is an ordered, changeable (mutable) collection of items.
# It is one of the most powerful data structures because it allows you to store multiple values in a single variable.

# Creating an empty list
# my_list = []
#
# # List with integers
# numbers = [10, 20, 30, 40]
#
# # List with mixed data types (Python allows this!)
# student = ["John", 101, 85.5, True]
#
# # List with strings (Common in automation for storing URLs or usernames)
# browsers = ["Chrome", "Firefox", "Edge", "Safari"]
#
# print(browsers)  # Output: ['Chrome', 'Firefox', 'Edge', 'Safari']
#
# # Accessing the list items
fruits = ["apple", "banana", "cherry"]
#
# print(fruits[0])  # apple
# print(fruits[1])  # banana
# print(fruits[2])  # cherry
# print(fruits[-1])  # cherry (Last item)
# print(fruits[-2])  # banana (Second to last)
#
# mylist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
#
# # Access index 2 to 4 (cherry, orange, kiwi)
# print(mylist[2:5])
#
# # Access from the beginning to index 3
# print(mylist[:4])  # ['apple', 'banana', 'cherry', 'orange']
#
# # Access from index 2 to the very end
# print(mylist[2:])  # ['cherry', 'orange', 'kiwi', 'melon', 'mango']
#
# # Access from 'orange' (-4) to 'melon' (-2)
# # Remember: the 'stop' index (-1) is excluded!
# print(mylist[-4:-1])  # ['orange', 'kiwi', 'melon']
#
# # Pick every second item from the whole list
# print(mylist[::2])  # ['apple', 'cherry', 'kiwi', 'mango']
#
# # Reverse the entire list
# print(mylist[::-1])  # ['mango', 'melon', 'kiwi'...]

# Because lists are **mutable** (changeable), you can easily update a single item or a whole range of items using their index.
# This is a huge advantage over strings, which you can't change once they are created.
#
# ---
#
# ### 1. Changing a Single Item
# To change one value, just point to its index and assign a new value using the `=` operator.
#
# ```python
# fruits = ["apple", "banana", "cherry"]
#
# # Change 'banana' (index 1) to 'blueberry'
# fruits[1] = "blueberry"
#
# print(fruits) # Output: ['apple', 'blueberry', 'cherry']
# ```
#
# ---
#
# ### 2. Changing a Range of Items
# You can replace a "slice" of the list with a new list of items.
#
# ```python
# mylist = ["apple", "banana", "cherry", "orange", "kiwi", "melon"]
#
# # Replace 'banana' and 'cherry' (indices 1 and 2)
# mylist[1:3] = ["blackcurrant", "watermelon"]
#
# print(mylist)
# # Output: ['apple', 'blackcurrant', 'watermelon', 'orange', 'kiwi', 'melon']
# ```
#
#
#
# ---
#
# ### 3. What if the lengths don't match?
# Python is flexible. If you replace 2 items with 3 items, the list simply grows to fit them.
#
# ```python
# # Replace ONE item (banana) with TWO items
# fruits = ["apple", "banana", "cherry"]
# fruits[1:2] = ["blackberry", "raspberry"]
#
# print(fruits) # Output: ['apple', 'blackberry', 'raspberry', 'cherry']


# Access Items using list
# 1. Basic for loop (The Recommended Way)
# This is called "Iterating over the sequence." Python picks up each item one by one and assigns it to the variable i.
#
# Python
# fruits = ["apple", "banana", "cherry", "orange"]
#
# for i in fruits:
#     print(i)
# Output:
#
# Plaintext
# apple
# banana
# cherry
# orange
# 2. Using range() and len() (The Index Way)
# Sometimes you need the index number (position) of the item while you are reading it. In this case, you loop through the numbers from 0 to the end of the list.
#
# Python
# fruits = ["apple", "banana", "cherry"]
#
# for i in range(len(fruits)):
#     print(f"Index {i} contains {fruits[i]}")
# Output:
#
# Plaintext
# Index 0 contains apple
# Index 1 contains banana
# Index 2 contains cherry
# 3. Using enumerate() (The Pro Way) 🚀
# If you need both the index and the value, enumerate() is the most efficient and readable way to do it.
#
# Python
# fruits = ["apple", "banana", "cherry"]
# Gemini said
# In Python, enumerate() is a built-in function that makes looping through a list much more powerful.
#  Normally, a for loop only gives you the item.
#  But enumerate() gives you two things at once: the index (the position number) and the value (the item itself).
for index, value in enumerate(fruits):
    print(f"Item {index} is {value}")
