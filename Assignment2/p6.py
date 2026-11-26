#Check given number is prime or not
num = int(input("Enter any number: "))

i = 1
count = 0
while i <= num :
    if num%i == 0:
        count = count + 1
    i = i+1

if count == 2 :
    print("THe given number is prime.")
else:
    print("The given number is not prime.")
        