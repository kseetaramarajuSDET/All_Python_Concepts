# types of methods
# 1: method without returning anything
# 2: method with return any thing


# 1: method without returning anything

def demo():
    print("Hello World")


demo()
print("-----------------------")
print(demo())

print("-----------------------")


# 2: method with return any thing

def demo2():
    return "Hello World"


print(demo2())
print("-----------------------")


# method with parameters

def demo3(name):
    print(f"Hello {name}")


demo3(213123)

print("-----------------------")


# keyword arguments - used to understand what argumnets are passed
def demo4(number, by):
    return number + by


print(demo4(number=2, by=3))
print("-----------------------")


# how to define optional parameters and default value for parameters

# here for by parameter we have given default argument(value) and made that parameter as optional
def demo5(number, by=7):
    return number + by


print(demo5(number=2))
print(demo5(number=2, by=10))
print("-----------------------")


# how we can take multiple objects as arguments in a method

def demo6(*numbers):
    total = 1
    for n in numbers:
        total = total * n
    return total


print(demo6(1, 2, 3, 4, 5))
print("-----------------------")


