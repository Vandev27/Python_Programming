# Check given number is armstrong ot not(for only 3 digit)
num = int(input("Enter any 3 digit number: "))
sum = 0
temp = num
while num != 0:
    rem = num % 10
    sum = sum + rem*3
    num = num // 10

if(sum == temp):
    print("Given number is armstrong")
else:
    print("Given number is not armstrong")