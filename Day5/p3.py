# Sum of n numbers
num = int(input("Enter any number: "))

sum = 0
i = 1
while i<=num:
    sum = sum+i
    print(i, end=" ")
    i+=1

print("\nSum of n numbers: ",sum)