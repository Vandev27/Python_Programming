#Find the largest of three numbers.
print("Enter three numbers: ")
a = int(input())
b = int(input())
c = int(input())

if a>b:
    if a>c:
        print("The largest number is:",a)
else:
    if b>c:
        print("The largest number is:",b)
    else:
        print("The largest number is:",c)