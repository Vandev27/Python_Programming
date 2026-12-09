#Swap two variables without using a third variable.

a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))

b = b + a
a = b - a
b = b - a

print("The first number is:",a)
print("The second number is:",b)