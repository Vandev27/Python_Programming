#Take two numbers as input and print their sum, difference, product and division.

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

print(add(a,b))
print(sub(a,b))
print(mul(a,b))
print(div(a,b))