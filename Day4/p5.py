# Take input 3 digit number from user and check pallandrome or not without using loop

num = int(input("Enter a 3 digit number: "))
print("Actual number is: ",num)

rem1 = num%10
rem2 = (num//10)%10
rem3 = num//100

rev = rem1*100 + rem2*10 + rem3

print("Reverse number is: ",rev)

if rev == num:
    print("Given number is pallandrome")
else:
    print("Given number is not pallandrome")