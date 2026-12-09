#Check whether a number is even or odd without using % .

num = int(input("Enter any number: "))

if (num//2)*2 == num:
    print("Even")
else:
    print("Odd")

if num/2 == int(num//2):
    print("Even")
else:
    print("Odd")

#Bitwise Operator
if num & 1 == 0:
    print("Even")
else:
    print("Odd") #HOw it works i have to understand in better way 