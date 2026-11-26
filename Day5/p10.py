# Check given number is pallandrome or not

num = int(input("Enter any number: "))
sum = 0 
temp = num
while num != 0:
    rem = num % 10
    sum = sum*10 + rem
    num = num//10

if(sum==temp):
    print("Given number is pallandrome")
else:
    print("Given number is not pallandrome")