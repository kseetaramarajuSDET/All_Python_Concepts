str = 's'

print(type(str))
print(str)

# print(int(str))  -- can not convert string to int type

# to convert from one type to another type of object

int_value = 10
float_value = 10.87
boolean_value = False

# float --> int
print(int(float_value))
# int --> float
print(float(int_value))
# string --> boolean
print(bool(str))

# when we try to convert any type to boolean for some characters it will show false

print(bool(0))
print(bool(""))
print(bool(None))  # None is object which represents null in it

# for remaining any characters it shows true
print(bool(43432))
print(bool("32csd"))
