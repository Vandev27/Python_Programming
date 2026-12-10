#Build a simple calculator using match (+, -, *, /)

def add(a,b):
    return  a+b

def sub(a,b):
    return  a-b

def mul(a,b):
    return  a*b

def div(a,b):
    if b == 0:
        return print("It can't be divide")
    else:
        return a/b

x = int(input("The value of first number is: "))
y = int(input("The value of second number is: "))

print("Click 1 for addition")
print("Click 2 for subtraction")
print("Click 3 for multiplcation")
print("Click 4 for divison")
inp = int(input())

if inp == 1:
    print(add(x,y))
elif inp == 2:
    print(sub(x,y))
elif inp == 3:
    print(mul(x,y))
elif inp == 4:
    print(div(x,y))
else:
    print("Ivalid Choice")