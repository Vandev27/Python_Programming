print("Before Exception: ")

try:
    x = int(input("Enter the value of x: "))
    y = int(input("Enter the value of y: "))
    z = x/y

    print("Value of x =",x)
    print("Value of y =",y)
    print("Add =",z)
 
    print("After exception")

except ZeroDivisionError:
    print("After Exception : Not divisible by 0")
except ValueError:
    print("Cannot enter any string: ")

print("After Exception")