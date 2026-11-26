# Sum of odd numbers upyo n numbers
num = int(input("Enter any number: "))

sum = 0
i = 1
while i<=num:
    if i%2 != 0:
        sum = sum+i
    i += 1 

print("Sum: ",sum)