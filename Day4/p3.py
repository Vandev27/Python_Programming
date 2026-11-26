# Take input 3 digit number from user and sum of all digits without using loop

num = int(input("Enter a 3 digit number: "))

rem1 = num%10
rem2 = (num//10)%10
rem3 = num//100

sum = rem1+rem2+rem3
print("Sum of all digits is: ",sum)