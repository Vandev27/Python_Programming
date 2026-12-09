#Print given number into reverse order, then sum of all digits then check resultant value is prime or not
num = int(input("Enter any number: "))

sum = 0
rev = 0
while num != 0:
    digit = num%10
    sum = sum + digit
    rev = rev*10 + digit
    num = num//10

print("The reverse number is:",rev)

count = 0
for i in range(1,sum+1):
    if sum%i == 0:
        count = count + 1

if count == 2:
    print("The resultant value is prime")
else:
    print("The resultant value is not prime")