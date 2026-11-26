# Take 3 digit input and check whether it is armstrong or not without using loop
num =  int(input("Enter a 3 digit number: "))

print('Actual number is: ',num)

rem1 = num%10
rem2 = (num//10)%10
rem3 = num //100

sum = rem1**3 + rem2**3 + rem3**3

if sum==num:
    print("Given number is armstrong")
else:
    print("Given number is not armstrong")