# 1: And 2: Or 3: Not

high_income = True
good_credit = True
student = False

# their is concept called short circuiting
# means if their is all and operators if any condition is failed then execution stops immediately and return false
# means if their is all or operators if any condition is true then execution stops immediately and return true

if high_income and good_credit and student:
    print(" Eligible")
else:
    print(" Not Eligible")

if high_income and good_credit and not student:
    print(" Eligible")
else:
    print(" Not Eligible")

if high_income or good_credit or not student:
    print(" Eligible")
else:
    print(" Not Eligible")

# Chaining Comparison Operators

age = 26
# if age >=18 and age <=65:
if 18 <= age <= 65:  # the above line and below line are same that we call it as chaining the operators
    print(" Eligible")
else:
    print(" Not Eligible")
