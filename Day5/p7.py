# Find the factorial of any given number
num = int(input("Enter any number: "))

f = 1
i = 1
while i<=num:
    f = f*i
    i += 1

print("Factorial is: ",f)