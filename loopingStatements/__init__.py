for numbers in range(4):
    print("Attempt " + (numbers + 1) * ".")

print("---------------------------")

for numbers in range(1, 4):
    print("Attempt " + numbers * ".")

print("---------------------------")

for numbers in range(0, 10, 2):
    print("Attempt " + numbers * ".")
print("---------------------------")
# 1. The range() Function
# The range function takes up to three arguments: range(start, stop, step).
#
# 1 (Start): The loop starts at number 1.
# 10 (Stop): The loop goes up to, but does not include 10.
#
# 2 (Step): This is the increment. Instead of counting by 1, Python skips a number.
#
# The "Step" (2) in Action:
# Without the 2, your loop would go: 1, 2, 3, 4, 5, 6, 7, 8, 9.
# With the 2, it jumps: 1, 3, 5, 7, 9.


messageSent = False

for numbers in range(4):
    print("Attempt ")
    if messageSent:
        print(" successful ")
        break
    else:
        print(" failed ")
else:
    print("No more attempts ")

# their is else for FOR Loop as well


# Nested Loops

for x in range(2):
    for y in range(2):
        print(f"({x},{y})")

print("------------------------")

# Iteable
for x in "python":
    print(x)

print("------------------------")

for x in [1, 2, 3, 4]:
    print(x)

print("------------------------")

# While loops

number = 100
while number > 0:
    print(number)
    number = number // 2

# take input from user and comapare

command = ""
while command.lower() != "quit":
    command = input(">")
    print("ECHO : " + command)

print("------------------------")
# Infinite Loops

while True:
    s = input(">")
    if s.lower() == "quit":
        print("Echo : " + s)
        break

# print even numbers from 1 to 10
for n in range(1, 10):
    if n % 2 == 0:
        print(n)
